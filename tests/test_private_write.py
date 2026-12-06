"""The atomic write's temporary file: it is made with the store's own mode, so a private store is never readable by
others, not even while it is written."""
import importlib.util
import json
import os
import pathlib
import stat
import tempfile
import unittest
from unittest import mock

PROGRAM = pathlib.Path(__file__).resolve().parents[1] / "checklists.py"
_spec = importlib.util.spec_from_file_location("checklists", PROGRAM)
checklists = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checklists)

STORE = {"checklists": [{"id": 1, "title": "Groceries"}], "entries": []}


class PrivateWrite(unittest.TestCase):
    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.path = self.root / "checklists.json"
        self.umask = os.umask(0o022)
        self.addCleanup(os.umask, self.umask)
        self.modes = []
        fsync = os.fsync

        def watched(fd):
            self.modes.append(stat.S_IMODE(os.fstat(fd).st_mode))
            return fsync(fd)

        patcher = mock.patch.object(checklists.os, "fsync", side_effect=watched)
        patcher.start()
        self.addCleanup(patcher.stop)

    def stored(self, mode):
        self.path.write_text(json.dumps(STORE), encoding="utf-8")
        os.chmod(self.path, mode)

    def test_a_private_store_is_never_readable_by_others(self):
        self.stored(0o600)
        checklists.save(self.root, STORE)
        self.assertEqual(self.modes, [0o600])
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)

    def test_the_temporary_file_has_the_store_mode_while_written(self):
        self.stored(0o640)
        checklists.save(self.root, STORE)
        self.assertEqual(self.modes, [0o640])
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o640)

    def test_a_stale_temporary_file_does_not_lend_its_mode(self):
        self.stored(0o600)
        stale = self.path.with_name(f".{self.path.name}.{os.getpid()}.tmp")
        stale.write_text("stale", encoding="utf-8")
        os.chmod(stale, 0o666)
        checklists.save(self.root, STORE)
        self.assertEqual(self.modes, [0o600])
        self.assertFalse(stale.exists())

    def test_a_new_store_takes_the_umask(self):
        checklists.save(self.root, STORE)
        self.assertEqual(self.modes, [0o644])
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), STORE)


if __name__ == "__main__":
    unittest.main()
