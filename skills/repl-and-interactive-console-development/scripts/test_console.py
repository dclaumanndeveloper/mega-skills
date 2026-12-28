import os
import pty
import tempfile
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from console_demo import Session


class Console(unittest.TestCase):
    def test_isolation_and_reset(self):
        a, b = Session(), Session()
        a.submit("total=9")
        self.assertEqual(a.complete("tot"), ["total"])
        self.assertEqual(b.complete("tot"), [])
        with self.assertRaises(ValueError):
            b.submit("total")
        b.submit("total=4")
        a.submit(":reset")
        self.assertEqual(a.submit(":vars"), "{}")
        self.assertEqual(b.submit("total"), "4")

    def test_limits_and_recovery(self):
        session = Session()
        session.submit("x=5")
        for line in ["x=run()", "x=2**100", "x=True", "x=1//0", "x=1+", "x=" + "9"*50,
                     "("*17, "1+"*50+"1", "1"*513, "x=1=2"]:
            with self.subTest(line=line), self.assertRaises((SyntaxError, ValueError, ZeroDivisionError)):
                session.submit(line)
            self.assertEqual(session.submit("x"), "5")
        with patch("console_demo.time.monotonic", side_effect=[0, 1]):
            with self.assertRaisesRegex(ValueError, "time limit"):
                session.submit("x=0")
        self.assertEqual(session.submit("x"), "5")

    def test_history(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "history")
            for commands in [b"saved=2\n private=3\n:quit\n", b"other=5\n:quit\n"]:
                master, slave = pty.openpty()
                try:
                    os.write(master, commands)
                    subprocess.run([sys.executable, "console_demo.py", "--history", str(path)],
                                   stdin=slave, stdout=subprocess.PIPE, timeout=5, check=True)
                finally:
                    os.close(master)
                    os.close(slave)
            self.assertEqual(path.stat().st_mode & 0o077, 0)
            self.assertEqual(path.read_text().splitlines(), ["saved=2", "other=5"])

    def test_cli(self):
        run = subprocess.run([sys.executable, "console_demo.py"], text=True, timeout=5,
                             input="x=(1+\n2)*3\n(\n:cancel\nx=bad()\nx//2\n:quit\n",
                             capture_output=True, check=True)
        self.assertEqual(run.stdout, "9\nok\n4\n")
        self.assertIn("unsupported", run.stderr)


if __name__ == "__main__":
    unittest.main()
