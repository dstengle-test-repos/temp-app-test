"""An entry request that is wrong in both its label and its checklist names both in one refusal (checklists#r10, r12)."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

PROGRAM = pathlib.Path(__file__).parents[1] / "checklists.py"


class BlankLabelOnUnknownChecklist(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = folder.name

    def run_program(self, *args):
        return subprocess.run([sys.executable, str(PROGRAM), "--root", self.root, *args],
                              capture_output=True, text=True, check=False)

    def test_response_names_label_and_checklist(self):
        for label in ("   ", ""):
            with self.subTest(label=label):
                run = self.run_program("--json", "add", "99", "--label", label)
                self.assertEqual(run.returncode, 1)
                response = json.loads(run.stdout)
                self.assertEqual(response["outcome"], "refused")
                self.assertEqual(response["errors"], [
                    {"reason": "no label", "names": ["parameter:label"]},
                    {"reason": "checklist that does not exist", "names": ["checklist:99"]}])
                self.assertFalse((pathlib.Path(self.root) / "checklists.json").exists())

    def test_text_prints_both(self):
        run = self.run_program("add", "99", "--label", "   ")
        self.assertEqual(run.returncode, 1)
        self.assertIn("(no label): --label", run.stderr)
        self.assertIn("(checklist that does not exist): ", run.stderr)

    def test_blank_label_on_known_checklist_names_only_the_label(self):
        self.run_program("make", "--title", "T")
        response = json.loads(self.run_program("--json", "add", "1", "--label", "   ").stdout)
        self.assertEqual([e["names"] for e in response["errors"]], [["parameter:label"]])

    def test_missing_label_names_only_the_label(self):
        response = json.loads(self.run_program("--json", "add", "99").stdout)
        self.assertEqual([e["names"] for e in response["errors"]], [["parameter:label"]])


if __name__ == "__main__":
    unittest.main()
