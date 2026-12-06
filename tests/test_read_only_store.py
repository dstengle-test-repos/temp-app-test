"""A checklists.json the user cannot write: a request that saves is answered with a broken envelope naming
file:checklists.json, before any temporary file is written, and the file is left as it was; a request that only
reads still answers."""
import json
import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

from test_add_refusal import PROGRAM  # the program, located once by the suite

STORE = {"checklists": [{"id": 1, "title": "Groceries"}],
         "entries": [{"id": 1, "checklist": 1, "label": "Milk", "status": "open"}]}
SAVING = [["make", "--title", "T"], ["add", "1", "--label", "L"], ["tick", "1", "1"]]
READING = [["list"], ["show", "1"]]
BROKEN = {"outcome": "broken", "content": None, "notices": [],
          "errors": [{"reason": "read-only store", "names": ["file:checklists.json"]}]}


@unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root writes any file")
class ReadOnlyStore(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.path = self.root / "checklists.json"
        self.path.write_text(json.dumps(STORE, indent=1) + "\n", encoding="utf-8")
        self.path.chmod(0o444)
        self.addCleanup(self.path.chmod, 0o644)
        self.content = self.path.read_bytes()

    def run_program(self, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", str(self.root), *args],
                              capture_output=True, text=True, check=False)

    def assert_unchanged(self):
        self.assertEqual(self.path.read_bytes(), self.content)
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o444)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["checklists.json"])

    def test_a_save_is_broken_under_json(self):
        for command in SAVING:
            with self.subTest(command[0]):
                run = self.run_program("--json", *command)
                self.assertEqual(run.returncode, 1, run.stderr)
                self.assertEqual(run.stderr, "")
                self.assertEqual(json.loads(run.stdout), BROKEN)
                self.assert_unchanged()

    def test_a_save_is_broken_as_text(self):
        for command in SAVING:
            with self.subTest(command[0]):
                run = self.run_program(*command)
                self.assertEqual(run.returncode, 1, run.stderr)
                self.assertEqual(run.stdout, "")
                self.assertEqual(run.stderr, "checklists: broken (read-only store): file:checklists.json\n")
                self.assertNotIn("Traceback", run.stderr)
                self.assert_unchanged()

    def test_a_read_still_answers(self):
        for command in READING:
            with self.subTest(command[0]):
                run = self.run_program("--json", *command)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(json.loads(run.stdout)["outcome"], "returned")
                self.assert_unchanged()

    def test_a_writable_file_still_saves(self):
        self.path.chmod(0o644)
        run = self.run_program("--json", "tick", "1", "1")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8"))["entries"][0]["status"], "ticked")


if __name__ == "__main__":
    unittest.main()
