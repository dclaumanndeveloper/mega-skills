from graphlib import CycleError
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from incremental import build


class Incremental(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cache = Path(tmp.name)
        self.sources = json.loads(Path("example.json").read_text())
        self.initial, _ = build(self.sources, self.cache)
        self.file = next(self.cache.glob("*.json"))

    def test_selective(self):
        self.assertEqual(self.initial["total"]["value"], 42)
        self.sources["subtotal"] = " price * quantity "
        with patch("incremental.compiler.compile_expression", side_effect=AssertionError):
            self.assertEqual(build(self.sources, self.cache), (self.initial, []))
        self.sources["price"] = "5+5"
        self.assertEqual(build(self.sources, self.cache)[1], ["price"])
        self.sources["price"] = "11"
        result, changed = build(self.sources, self.cache)
        self.assertEqual(changed, ["price", "subtotal", "total"])
        self.assertEqual(result["total"]["value"], 46)
        self.assertEqual(result, build(self.sources, self.cache, clean=True, workers=1)[0])

    def test_corruption(self):
        data = json.loads(self.file.read_text())
        data["modules"]["price"]["artifact"]["value"] = 999
        self.file.write_text(json.dumps(data))
        self.assertEqual(build(self.sources, self.cache), (self.initial, ["price"]))
        self.file.write_bytes(b"{")
        result, changed = build(self.sources, self.cache)
        self.assertEqual(result, self.initial)
        self.assertEqual(set(changed), set(self.sources))

    def test_failure_preserves_cache(self):
        original = self.file.read_bytes()
        for source, error in [("total", CycleError), ("missing", ValueError), ("3+", ValueError)]:
            with self.assertRaises(error):
                build(dict(self.sources, price=source), self.cache)
            self.assertEqual(original, self.file.read_bytes())

    def test_removal_and_version(self):
        del self.sources["total"]
        build(self.sources, self.cache)
        self.assertNotIn("total", json.loads(self.file.read_text())["modules"])
        with patch("incremental.VERSION", "new-toolchain"):
            self.assertEqual(set(build(self.sources, self.cache)[1]), set(self.sources))


if __name__ == "__main__":
    unittest.main()
