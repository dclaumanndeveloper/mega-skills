import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import toolchain as tc


class ToolchainTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "tools"
        self.project = Path(tmp.name) / "project"
        self.project.mkdir()

    def cli(self, *args):
        return subprocess.check_output([sys.executable, "-B", str(tc.HERE), "--home",
                                        str(self.home), *args], cwd=self.project, text=True, timeout=15)

    def test_project_selection(self):
        original = os.environ["PATH"]
        self.cli("install", "1.0.0")
        self.cli("pin", "1.0.0")
        child = self.project / "child"
        child.mkdir()
        self.assertEqual(json.loads(tc.run(self.home, child, "base*2"))["result"], 40)
        self.cli("update", "1.1.0")
        self.assertEqual(json.loads(self.cli("run", "base*2")), {"version": "1.1.0", "result": 42})
        tc.pin(self.home, child, "1.0.0")
        self.assertEqual(tc.selected(child), "1.0.0")
        self.assertEqual(tc.selected(self.project), "1.1.0")
        self.assertEqual(original, os.environ["PATH"])

    def test_offline_and_corruption(self):
        tc.install(self.home, "1.0.0")
        tc.remove(self.home, "1.0.0")
        with patch.object(tc.pm, "registry", side_effect=AssertionError):
            tc.install(self.home, "1.0.0", offline=True)
            tc.pin(self.home, self.project, "1.0.0")
            self.assertEqual(json.loads(tc.run(self.home, self.project, "base"))["result"], 20)
            tc.remove(self.home, "1.0.0")
            next((self.home / "downloads/1.0.0/cache").iterdir()).write_bytes(b"99")
            with self.assertRaisesRegex(ValueError, "corrupt"):
                tc.install(self.home, "1.0.0", offline=True)

    def test_invalid_pin_and_modified_compiler(self):
        (self.project / tc.PIN).write_text("../bad")
        with self.assertRaises(ValueError):
            tc.selected(self.project)
        tc.install(self.home, "1.1.0")
        tc.pin(self.home, self.project, "1.1.0")
        (self.home / tc.HOST / "1.1.0/compiler.py").write_text("broken")
        with self.assertRaisesRegex(ValueError, "compiler changed"):
            tc.run(self.home, self.project, "base")


if __name__ == "__main__":
    unittest.main()
