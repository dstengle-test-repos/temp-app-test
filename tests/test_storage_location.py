"""Where checklists.json is kept: without --root, in $XDG_DATA_HOME/checklists/, or ~/.local/share/checklists/ when
XDG_DATA_HOME is unset or empty, the folder made when missing; --root names another folder. A checklists.json in the
current folder, when the set place has none, is moved there once with a notice on stderr; a store already in the set
place is never overwritten. Each run sets HOME and XDG_DATA_HOME to a temporary folder."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

PROGRAM = pathlib.Path(__file__).resolve().parents[1] / "checklists.py"


def store(*titles):
    return {"checklists": [{"id": n, "title": t} for n, t in enumerate(titles, 1)], "entries": []}


class StorageLocationTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = pathlib.Path(folder.name)
        self.home = self.top / "home"
        self.work = self.top / "work"
        self.home.mkdir()
        self.work.mkdir()
        self.default = self.home / ".local" / "share" / "checklists" / "checklists.json"

    def run_program(self, *args, data_home=None):
        env = {k: v for k, v in os.environ.items() if k != "XDG_DATA_HOME"}
        env["HOME"] = str(self.home)
        if data_home is not None:
            env["XDG_DATA_HOME"] = str(data_home)
        return subprocess.run([sys.executable, str(PROGRAM), *args], cwd=self.work, env=env,
                              capture_output=True, text=True, check=False)

    def titles(self, path):
        return [c["title"] for c in json.loads(path.read_text())["checklists"]]


class SetPlace(StorageLocationTest):
    def test_default_place_is_made_and_used(self):
        run = self.run_program("make", "--title", "Groceries")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.titles(self.default), ["Groceries"])
        self.assertFalse((self.work / "checklists.json").exists())

    def test_later_commands_read_the_set_place_from_any_folder(self):
        self.run_program("make", "--title", "Groceries")
        self.work = self.top / "elsewhere"
        self.work.mkdir()
        run = self.run_program("list")
        self.assertEqual(run.stdout.split("\n")[0], "1 Groceries")

    def test_empty_xdg_data_home_uses_the_default(self):
        self.run_program("make", "--title", "Groceries", data_home="")
        self.assertEqual(self.titles(self.default), ["Groceries"])

    def test_xdg_data_home(self):
        data = self.top / "data"
        self.run_program("make", "--title", "Groceries", data_home=data)
        self.assertEqual(self.titles(data / "checklists" / "checklists.json"), ["Groceries"])
        self.assertFalse(self.default.exists())

    def test_root_names_another_folder(self):
        other = self.top / "other"
        other.mkdir()
        self.run_program("--root", str(other), "make", "--title", "Groceries")
        self.assertEqual(self.titles(other / "checklists.json"), ["Groceries"])
        self.assertFalse(self.default.exists())

    def test_reading_without_a_store_makes_no_file_in_the_current_folder(self):
        run = self.run_program("list")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertFalse((self.work / "checklists.json").exists())


class MoveOnce(StorageLocationTest):
    def test_a_store_in_the_current_folder_is_moved_with_a_notice(self):
        (self.work / "checklists.json").write_text(json.dumps(store("Old")))
        run = self.run_program("make", "--title", "New")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertFalse((self.work / "checklists.json").exists())
        self.assertEqual(self.titles(self.default), ["Old", "New"])
        self.assertIn("moved", run.stderr)
        self.assertIn(str(self.default), run.stderr)

    def test_the_notice_leaves_json_output_whole(self):
        (self.work / "checklists.json").write_text(json.dumps(store("Old")))
        run = self.run_program("--json", "list")
        self.assertEqual(json.loads(run.stdout)["content"], [{"id": 1, "title": "Old"}])
        self.assertIn("moved", run.stderr)

    def test_moved_once_only(self):
        (self.work / "checklists.json").write_text(json.dumps(store("Old")))
        self.run_program("list")
        run = self.run_program("list")
        self.assertEqual(run.stderr, "")

    def test_a_store_in_the_set_place_is_never_overwritten(self):
        self.default.parent.mkdir(parents=True)
        self.default.write_text(json.dumps(store("Kept")))
        (self.work / "checklists.json").write_text(json.dumps(store("Here")))
        run = self.run_program("list")
        self.assertEqual(run.stdout.split("\n")[0], "1 Kept")
        self.assertEqual(self.titles(self.default), ["Kept"])
        self.assertEqual(self.titles(self.work / "checklists.json"), ["Here"])
        self.assertNotIn("moved", run.stderr)

    def test_no_move_under_root(self):
        other = self.top / "other"
        other.mkdir()
        (self.work / "checklists.json").write_text(json.dumps(store("Here")))
        self.run_program("--root", str(other), "make", "--title", "New")
        self.assertEqual(self.titles(self.work / "checklists.json"), ["Here"])
        self.assertFalse(self.default.exists())


if __name__ == "__main__":
    unittest.main()
