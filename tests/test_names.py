"""A checklist's title is its name (b12): a command takes it wherever it takes a checklist's id, an argument of digits
only is an id, the title is shown wherever the id is, and two checklists of one title an old store holds still load."""
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

PROGRAM = pathlib.Path(__file__).resolve().parents[1] / "checklists.py"
_spec = importlib.util.spec_from_file_location("checklists", PROGRAM)
checklists = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checklists)


class NamesTest(unittest.TestCase):
    titles = ()

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = pathlib.Path(folder.name) / "checklists.json"
        self.path.write_text(json.dumps({
            "checklists": [{"id": n, "title": t} for n, t in enumerate(self.titles, 1)], "entries": []}))

    def run_program(self, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", str(self.path.parent), *args],
                              capture_output=True, text=True, check=False)

    def request(self, *args):
        run = self.run_program("--json", *args)
        self.assertEqual(run.stderr, "")
        response = json.loads(run.stdout)
        self.assertEqual(run.returncode, 1 if response["errors"] else 0)
        return response

    def text(self, *args):
        run = self.run_program(*args)
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        return run.stdout

    def entries(self):
        return json.loads(self.path.read_text())["entries"]

    def check_refused(self, args, *errors, notices=()):
        before = self.path.read_text()
        response = self.request(*args)
        self.assertEqual((response["outcome"], response["content"]), ("refused", None))
        self.assertEqual(response["notices"], list(notices))
        self.assertEqual([(e["reason"], e["names"]) for e in response["errors"]], list(errors))
        self.assertEqual(self.path.read_text(), before)


class Find(NamesTest):
    """The service's own answers, which a command's checklist argument passes on as they are."""
    titles = ("Groceries", "Packing", "Groceries", "7")

    def test_a_title_finds_its_checklist_among_others(self):
        store = checklists.load(self.path.parent)
        self.assertEqual(checklists.find(store, "Packing")["content"], {"id": 2, "title": "Packing"})

    def test_digits_are_a_title_to_the_service(self):
        store = checklists.load(self.path.parent)
        self.assertEqual(checklists.find(store, "7")["content"], {"id": 4, "title": "7"})

    def test_a_command_answers_with_its_refusals(self):
        store = checklists.load(self.path.parent)
        for title in ("Groceries", "Books"):
            refusal = checklists.find(store, title)
            self.assertEqual(refusal["outcome"], "refused")
            for command in (["show", title], ["add", title, "--label", "Milk"], ["tick", title, "1"]):
                with self.subTest(command):
                    self.assertEqual(self.request(*command), refusal)


class ByTitle(NamesTest):
    titles = ("Groceries", "Packing list")

    def test_an_entry_is_added_by_title(self):
        self.assertEqual(self.request("add", "Packing list", "--label", "Passport")["content"], {
            "id": 1, "checklist": 2, "checklist_title": "Packing list", "label": "Passport", "status": "open"})
        self.assertEqual(self.entries(), [{"id": 1, "checklist": 2, "label": "Passport", "status": "open"}])

    def test_a_checklist_is_shown_by_title_as_by_id(self):
        self.request("add", "1", "--label", "Milk")
        self.request("add", "2", "--label", "Passport")
        shown = self.request("show", "Packing list")
        self.assertEqual(shown["content"], {"id": 2, "title": "Packing list", "entries": [
            {"id": 1, "checklist": 2, "checklist_title": "Packing list", "label": "Passport", "status": "open"}]})
        self.assertEqual(self.request("show", "2"), shown)

    def test_an_entry_is_ticked_by_title(self):
        self.request("add", "1", "--label", "Milk")
        self.request("add", "2", "--label", "Passport")
        self.assertEqual(self.request("tick", "Packing list", "1")["content"], {
            "id": 1, "checklist": 2, "checklist_title": "Packing list", "label": "Passport", "status": "ticked"})
        self.assertEqual([e["status"] for e in self.entries()], ["open", "ticked"])
        self.assertEqual(self.text("tick", "Groceries", "1"), "1 [x] Milk (1 Groceries)\n")

    def test_a_title_no_checklist_has_is_refused_by_that_title(self):
        self.request("add", "Groceries", "--label", "Milk")
        absent = ("checklist that does not exist", ["checklist:groceries"])
        self.check_refused(["show", "groceries"], absent)
        self.check_refused(["tick", "groceries", "1"], absent)
        self.check_refused(["add", "groceries", "--label", "Milk"], absent)
        self.check_refused(["add", "groceries", "--label", " "], ("no label", ["parameter:label"]), absent)

    def test_a_title_in_use_is_refused_naming_its_id_and_title(self):
        self.check_refused(["make", "--title", "Groceries"], ("checklist that exists", ["checklist:1 Groceries"]))

    def test_text_shows_the_title_with_the_id(self):
        self.assertEqual(self.text("add", "Groceries", "--label", "Milk"), "1 [ ] Milk (1 Groceries)\n")
        self.assertEqual(self.text("show", "1"), "1 Groceries\n1 [ ] Milk\n")
        self.assertEqual(self.text("show", "2"), "2 Packing list\n")
        self.assertEqual(self.text("list"), "1 Groceries\n2 Packing list\n")
        self.assertEqual(self.text("make", "--title", "Books"), "3 Books\n")


class Digits(NamesTest):
    titles = ("2", "Groceries", "7", "²")

    def test_an_argument_of_digits_is_an_id(self):
        self.assertEqual(self.request("show", "2")["content"]["title"], "Groceries")
        self.assertEqual(self.request("add", "2", "--label", "Milk")["content"]["checklist"], 2)
        self.assertEqual(self.request("show", "1")["content"]["title"], "2")

    def test_digits_that_are_only_a_title_are_an_unknown_id(self):
        self.check_refused(["show", "7"], ("checklist that does not exist", ["checklist:7"]))

    def test_leading_zeros_do_not_change_an_id(self):
        self.assertEqual(self.request("show", "002")["content"]["title"], "Groceries")

    def test_digits_past_any_id_are_an_unknown_id(self):
        long = "9" * 5000
        self.check_refused(["show", long], ("checklist that does not exist", ["checklist:" + long]))

    def test_a_character_that_is_no_decimal_digit_is_a_title(self):
        self.assertEqual(self.request("show", "²")["content"]["id"], 4)


class OldDuplicates(NamesTest):
    titles = ("Groceries", "Packing", "Groceries")
    kept = ("checklist:1 Groceries", "checklist:3 Groceries")
    both = ("title of several checklists", ["parameter:title", *kept])
    asks = ("give the checklist's id",)

    def test_the_store_loads(self):
        self.assertEqual([c["id"] for c in self.request("list")["content"]], [1, 2, 3])

    def test_each_is_reached_by_its_id(self):
        self.assertEqual(self.request("add", "3", "--label", "Milk")["content"]["checklist"], 3)
        self.assertEqual(self.request("show", "1")["content"]["entries"], [])
        self.assertEqual(len(self.request("show", "3")["content"]["entries"]), 1)

    def test_their_title_is_refused_asking_for_the_id(self):
        self.request("add", "1", "--label", "Bread")
        self.check_refused(["show", "Groceries"], self.both, notices=self.asks)
        self.check_refused(["tick", "Groceries", "1"], self.both, notices=self.asks)
        self.check_refused(["add", "Groceries", "--label", "Milk"], self.both, notices=self.asks)
        self.check_refused(["add", "Groceries", "--label", " "], ("no label", ["parameter:label"]), self.both,
                           notices=self.asks)

    def test_text_asks_for_the_id(self):
        run = self.run_program("show", "Groceries")
        self.assertEqual((run.returncode, run.stdout), (1, ""))
        self.assertEqual(run.stderr, "checklists: refused (title of several checklists): title, "
                                     "checklist:1 Groceries, checklist:3 Groceries\n"
                                     "checklists: give the checklist's id\n")

    def test_entries_of_one_numbering_are_numbered_on_each(self):
        store = json.loads(self.path.read_text())
        store["entries"] = [{"id": n, "checklist": c, "label": f"L{n}", "status": "open"}
                            for n, c in enumerate((1, 3, 1, 3), 1)]
        self.path.write_text(json.dumps(store))
        self.assertEqual(self.text("show", "1"), "1 Groceries\n1 [ ] L1\n2 [ ] L3\n")
        self.assertEqual(self.text("tick", "3", "2"), "2 [x] L4 (3 Groceries)\n")
        self.assertEqual([e["status"] for e in self.entries()], ["open", "open", "open", "ticked"])

    def test_another_title_still_names_its_checklist(self):
        self.assertEqual(self.request("show", "Packing")["content"]["id"], 2)

    def test_a_third_is_refused(self):
        self.check_refused(["make", "--title", "Groceries"], ("checklist that exists", list(self.kept)))


if __name__ == "__main__":
    unittest.main()
