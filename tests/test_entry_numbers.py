"""Entries are numbered from 1 on each checklist (checklists#r13, r14): a tick names the checklist and the entry's
number on it, and a checklists.json of v0.1.0, whose entries share one numbering, loads with the new numbers."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

PROGRAM = pathlib.Path(__file__).parents[1] / "checklists.py"


def entry(number, checklist, label, status="open"):
    return {"id": number, "checklist": checklist, "label": label, "status": status}


class EntryNumbersTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.path = self.root / "checklists.json"

    def run_program(self, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", str(self.root), *args],
                              capture_output=True, text=True, check=False)

    def content(self, *args):
        return json.loads(self.run_program("--json", *args).stdout)["content"]

    def statuses(self):
        return {e["label"]: e["status"] for e in json.loads(self.path.read_text())["entries"]}


class EachChecklist(EntryNumbersTest):
    def setUp(self):
        super().setUp()
        self.run_program("make", "--title", "Groceries")
        self.run_program("make", "--title", "Trip")

    def test_an_added_entry_is_numbered_on_its_checklist(self):
        added = [self.content("add", c, "--label", label)["id"]
                 for c, label in (("1", "Milk"), ("2", "Passport"), ("1", "Bread"), ("2", "Map"))]
        self.assertEqual(added, [1, 1, 2, 2])

    def test_tick_2_1_ticks_the_first_entry_of_checklist_2(self):
        for c, label in (("1", "Milk"), ("2", "Passport")):
            self.run_program("add", c, "--label", label)
        self.assertEqual(self.content("tick", "2", "1"), {**entry(1, 2, "Passport", "ticked"), "checklist_title": "Trip"})
        self.assertEqual(self.statuses(), {"Milk": "open", "Passport": "ticked"})

    def test_tick_prints_the_entry_with_its_checklist(self):
        self.run_program("add", "2", "--label", "Passport")
        run = self.run_program("tick", "2", "1")
        self.assertEqual((run.returncode, run.stdout), (0, "1 [x] Passport (2 Trip)\n"))


class StoreOfV010(EntryNumbersTest):
    OLD = {"checklists": [{"id": 1, "title": "Groceries"}, {"id": 2, "title": "Trip"}],
           "entries": [entry(1, 1, "Milk"), entry(2, 2, "Passport", "ticked"), entry(3, 1, "Bread", "ticked"),
                       entry(4, 2, "Map")]}

    def setUp(self):
        super().setUp()
        self.path.write_text(json.dumps(self.OLD, indent=1) + "\n")

    def test_show_gives_the_new_numbers(self):
        self.assertEqual(self.run_program("show", "1").stdout, "1 Groceries\n1 [ ] Milk\n2 [x] Bread\n")
        self.assertEqual(self.run_program("show", "2").stdout, "2 Trip\n1 [x] Passport\n2 [ ] Map\n")

    def test_tick_takes_the_new_number_and_keeps_the_rest(self):
        self.assertEqual(self.content("tick", "2", "2"),
                         {**entry(2, 2, "Map", "ticked"), "checklist_title": "Trip"})
        self.assertEqual(self.statuses(), {"Milk": "open", "Passport": "ticked", "Bread": "ticked", "Map": "ticked"})

    def test_add_follows_on_from_the_new_numbers(self):
        self.assertEqual(self.content("add", "2", "--label", "Tickets")["id"], 3)
        self.assertEqual([e["id"] for e in json.loads(self.path.read_text())["entries"]], [1, 1, 2, 2, 3])


if __name__ == "__main__":
    unittest.main()
