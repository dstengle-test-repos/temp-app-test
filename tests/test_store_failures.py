"""Store failures: a --root folder that does not exist, or a write of checklists.json that fails, is answered with a
broken envelope naming file:checklists.json and exit 1, never a traceback; the old file is left whole and no temporary
file is left."""
import contextlib
import importlib.util
import io
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

PROGRAM = pathlib.Path("checklists.py").resolve()  # the suite runs from the project folder
_spec = importlib.util.spec_from_file_location("checklists", PROGRAM)
checklists = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checklists)

STORE = {"checklists": [{"id": 1, "title": "Groceries"}],
         "entries": [{"id": 1, "checklist": 1, "label": "Milk", "status": "open"}]}
COMMANDS = [["make", "--title", "T"], ["add", "1", "--label", "L"], ["tick", "1", "1"], ["list"], ["show", "1"]]
WRITES = [["make", "--title", "T"], ["add", "1", "--label", "L"], ["tick", "1", "1"]]


def envelope(reason):
    return {"outcome": "broken", "content": None, "notices": [],
            "errors": [{"reason": reason, "names": ["file:checklists.json"]}]}


class Failures(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.path = self.root / "checklists.json"


class MissingRoot(Failures):
    def run_program(self, root, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", str(root), *args],
                              capture_output=True, text=True, check=False)

    def test_each_command_is_answered_under_json(self):
        missing = self.root / "missing"
        for command in COMMANDS:
            with self.subTest(command[0]):
                run = self.run_program(missing, "--json", *command)
                self.assertEqual((run.returncode, run.stderr), (1, ""))
                self.assertEqual(json.loads(run.stdout), envelope("store folder that does not exist"))
                self.assertFalse(missing.exists())

    def test_each_command_is_answered_as_text(self):
        missing = self.root / "missing"
        for command in COMMANDS:
            with self.subTest(command[0]):
                run = self.run_program(missing, *command)
                self.assertEqual((run.returncode, run.stdout), (1, ""))
                self.assertEqual(run.stderr,
                                 "checklists: broken (store folder that does not exist): file:checklists.json\n")
                self.assertFalse(missing.exists())

    def test_a_file_in_the_folders_place_is_answered(self):
        self.path.write_text("old")
        run = self.run_program(self.path, "--json", "list")
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(json.loads(run.stdout), envelope("store folder that does not exist"))
        self.assertEqual(self.path.read_text(), "old")


class FailedWrite(Failures):
    def main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checklists.main(["--root", str(self.root), *args])
        return code, out.getvalue(), err.getvalue()

    def check(self, patch, *json_flag):
        old = json.dumps(STORE)
        for command in WRITES:
            with self.subTest(patch=patch, command=command[0], json=bool(json_flag)):
                self.path.write_text(old)
                with mock.patch(patch, side_effect=OSError("no space")):
                    code, out, err = self.main(*json_flag, *command)
                self.assertEqual(code, 1)
                if json_flag:
                    self.assertEqual((json.loads(out), err), (envelope("write that failed"), ""))
                else:
                    self.assertEqual((out, err), ("", "checklists: broken (write that failed): file:checklists.json\n"))
                self.assertEqual(self.path.read_text(), old)
                self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["checklists.json"])

    def test_a_failed_write_is_answered_under_json(self):
        for patch in ("os.fsync", "shutil.copymode", "os.replace"):
            self.check(patch, "--json")

    def test_a_failed_write_is_answered_as_text(self):
        for patch in ("os.fsync", "shutil.copymode", "os.replace"):
            self.check(patch)

    def test_a_failed_first_write_leaves_no_file(self):
        with mock.patch("os.replace", side_effect=OSError("read-only")):
            code, out, _ = self.main("--json", "make", "--title", "T")
        self.assertEqual((code, json.loads(out)), (1, envelope("write that failed")))
        self.assertEqual(list(self.root.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
