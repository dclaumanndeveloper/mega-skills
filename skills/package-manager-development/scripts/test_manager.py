import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import manager as pm


class ManagerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.lock = self.home / "mega.lock.json"
        self.index = pm.registry(pm.DEFAULT)

    def add(self):
        return pm.sync(self.home, "add", "answer@^1.0.0")

    def test_offline_and_remove(self):
        self.assertEqual(self.add()["values"]["answer"], 42)
        with patch("manager.registry", side_effect=AssertionError):
            self.assertEqual(pm.sync(self.home, offline=True)["rebuilt"], [])
            self.assertEqual(pm.sync(self.home, "remove", "answer", offline=True)["versions"], {})

    def test_update_and_conflict(self):
        self.add()
        self.index["base"]["1.2.0"] = dict(source="22", deps={}, sha256=pm.checksum(b"22"))
        with patch("manager.registry", return_value=self.index):
            self.assertEqual(pm.sync(self.home)["values"]["answer"], 42)
            updated = pm.sync(self.home, "update")
            self.assertEqual(updated["values"]["answer"], 44)
            self.assertEqual(updated["rebuilt"], ["base", "answer"])
            before = self.lock.read_bytes()
            with self.assertRaisesRegex(ValueError, "conflict"):
                pm.sync(self.home, "add", "base@2.0.0")
            self.assertEqual(self.lock.read_bytes(), before)

    def test_integrity(self):
        self.add()
        path = self.home / "cache" / pm.checksum(b"21")
        path.write_bytes(b"0")
        with self.assertRaisesRegex(ValueError, "corrupt"):
            pm.sync(self.home, offline=True)
        self.index["base"]["1.1.0"]["source"] = "99"
        with patch("manager.registry", return_value=self.index):
            with self.assertRaisesRegex(ValueError, "locked digest"):
                pm.sync(self.home)
            with self.assertRaisesRegex(ValueError, "registry digest"):
                pm.sync(self.home, "update")
        self.assertEqual(pm.sync(self.home)["values"]["answer"], 42)
        self.assertEqual(path.read_bytes(), b"21")

    def test_backtrack_and_cycles(self):
        self.index["answer"]["1.1.0"] = {"deps": {"base": "2.0.0"}}
        roots = {"answer": "^1.0.0"}
        self.assertEqual(pm.resolve(self.index, roots)["answer"], "1.0.0")
        self.index["answer"]["1.0.0"]["deps"] = {"answer": "1.0.0"}
        with self.assertRaisesRegex(ValueError, "cycle"):
            pm.resolve(self.index, roots)

    def test_versions(self):
        self.assertTrue(pm.accepts("^1.1.0", "1.10.0"))
        self.assertFalse(pm.accepts("^0.1.0", "0.2.0"))
        self.assertFalse(pm.accepts("^0.0.1", "0.0.2"))
        with self.assertRaises(ValueError):
            pm.version("01.2.3")

    def test_registry(self):
        with self.assertRaises(ValueError):
            pm.registry("http://example.invalid/index", private=True)
        with patch.dict("os.environ", MEGA_REGISTRY_TOKEN="demo"), patch("manager.build_opener") as opener:
            for private in (False, True):
                request = opener.return_value.open
                request.return_value = io.BytesIO(json.dumps(self.index).encode())
                self.assertEqual(pm.registry("https://example.invalid/index", private), self.index)
                self.assertEqual(request.call_args.args[0].get_header("Authorization"),
                                 "Bearer demo" if private else None)


if __name__ == "__main__":
    unittest.main()
