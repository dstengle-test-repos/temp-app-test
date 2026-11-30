"""The store's file, checklists.json: one that does not read as a store is answered with a broken envelope and left as
it is, and a write replaces the file whole or not at all."""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

PROGRAM = pathlib.Path(__file__).resolve().parents[1] / "checklists.py"
_spec = importlib.util.spec_from_file_location("checklists", PROGRAM)
checklists = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checklists)

ENTRY = {"id": 1, "checklist": 1, "label": "Milk", "status": "open"}
STORE = {"checklists": [{"id": 1, "title": "Groceries"}], "entries": [ENTRY]}
COMMANDS = [["make", "--title", "T"], ["add", "1", "--label", "L"], ["tick", "1", "1"], ["list"], ["show", "1"]]


def store(**changed):
    return json.dumps({**STORE, **changed}).encode()


DAMAGED = {
    "empty": b"",
    "cut short": store()[:30],
    "not UTF-8": b'{"checklists": "\xff"}',
    "nested too deep": b"[" * 200000,
    "a list": b"[]",
    "null": b"null",
    "no entries": b'{"checklists": []}',
    "no checklists": b'{"entries": []}',
    "checklists not a list": store(checklists={}),
    "a checklist that is no object": store(checklists=[1]),
    "a checklist without an id": store(checklists=[{"title": "T"}]),
    "a checklist without a title": store(checklists=[{"id": 1}]),
    "a checklist with a text id": store(checklists=[{"id": "1", "title": "T"}]),
    "entries not a list": store(entries=None),
    "an entry without a checklist": store(entries=[{k: v for k, v in ENTRY.items() if k != "checklist"}]),
    "an entry without a label": store(entries=[{k: v for k, v in ENTRY.items() if k != "label"}]),
    "an entry without a status": store(entries=[{k: v for k, v in ENTRY.items() if k != "status"}]),
    "an entry of another status": store(entries=[{**ENTRY, "status": "lost"}]),
}


class StoreTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.path = self.root / "checklists.json"

    def run_program(self, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", str(self.root), *args],
                              capture_output=True, text=True, check=False)

    def names(self):
        return sorted(p.name for p in self.root.iterdir())


class Damaged(StoreTest):
    def check_json(self, command):
        run = self.run_program("--json", *command)
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(run.stderr, "")
        self.assertEqual(json.loads(run.stdout), {
            "outcome": "broken", "content": None, "notices": [],
            "errors": [{"reason": "damaged store", "names": ["file:checklists.json"]}]})

    def test_each_damage_is_answered_under_json(self):
        for name, content in DAMAGED.items():
            with self.subTest(name):
                self.path.write_bytes(content)
                self.check_json(["list"])
                self.assertEqual(self.path.read_bytes(), content)

    def test_each_command_is_answered_and_the_file_unchanged(self):
        content = DAMAGED["cut short"]
        self.path.write_bytes(content)
        for command in COMMANDS:
            with self.subTest(command[0]):
                self.check_json(command)
                self.assertEqual(self.path.read_bytes(), content)
                self.assertEqual(self.names(), ["checklists.json"])

    def test_each_command_is_answered_as_text(self):
        content = DAMAGED["cut short"]
        self.path.write_bytes(content)
        for command in COMMANDS:
            with self.subTest(command[0]):
                run = self.run_program(*command)
                self.assertEqual((run.returncode, run.stdout), (1, ""))
                self.assertEqual(run.stderr, "checklists: broken (damaged store): file:checklists.json\n")
                self.assertEqual(self.path.read_bytes(), content)

    def test_a_directory_in_the_files_place_is_answered(self):
        self.path.mkdir()
        self.check_json(["make", "--title", "T"])
        self.assertEqual(list(self.path.iterdir()), [])

    def test_no_file_reads_as_an_empty_store(self):
        self.assertEqual(checklists.load(self.root), {"checklists": [], "entries": []})

    def test_a_store_reads_as_it_is(self):
        self.path.write_bytes(store())
        self.assertEqual(checklists.load(self.root), STORE)


class Write(StoreTest):
    def test_the_file_is_renamed_over_from_the_same_folder(self):
        self.path.write_text("old")
        seen = []
        real = os.replace

        def replace(source, target):
            seen.append((pathlib.Path(source).parent.resolve(), pathlib.Path(target).name))
            self.assertEqual(self.path.read_text(), "old")
            self.assertEqual(json.loads(pathlib.Path(source).read_text()), STORE)
            real(source, target)

        with mock.patch("os.replace", replace):
            checklists.save(self.root, STORE)
        self.assertEqual(seen, [(self.root.resolve(), "checklists.json")])
        self.assertEqual(json.loads(self.path.read_text()), STORE)
        self.assertEqual(self.names(), ["checklists.json"])

    def test_a_write_that_fails_leaves_the_old_file_and_no_other(self):
        self.path.write_text("old")
        for call in ("os.fsync", "os.replace"):
            with self.subTest(call):
                with mock.patch(call, side_effect=OSError("no space")), self.assertRaises(OSError):
                    checklists.save(self.root, STORE)
                self.assertEqual(self.path.read_text(), "old")
                self.assertEqual(self.names(), ["checklists.json"])

    def test_the_files_mode_is_kept(self):
        self.path.write_text("old")
        self.path.chmod(0o640)
        checklists.save(self.root, STORE)
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o640)

    def test_a_link_stays_a_link(self):
        kept = self.root / "kept.json"
        kept.write_text("old")
        self.path.symlink_to(kept)
        checklists.save(self.root, STORE)
        self.assertTrue(self.path.is_symlink())
        self.assertEqual(json.loads(kept.read_text()), STORE)


if __name__ == "__main__":
    unittest.main()
