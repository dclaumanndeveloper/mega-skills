import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from formatter import format_code


def cli(text, *options):
    return subprocess.run([sys.executable, "formatter.py", *options],
                          input=text.encode(), capture_output=True, timeout=5)


class Formatter(unittest.TestCase):
    def test_golden(self):
        literal = r'"olá  # } \" {"'
        source = 'app{\r\n# a  b\r\nx=' + literal + '# fim\r\n}'
        expected = 'app {\r\n  # a  b\r\n  x = ' + literal + '  # fim\r\n}'
        self.assertEqual(format_code(source), expected)
        self.assertEqual(format_code(expected), expected)

    def test_range_config_and_check(self):
        with tempfile.TemporaryDirectory() as folder:
            config = Path(folder, "style.json")
            config.write_text('{"indent":4}')
            result = cli("a{\nx=1\n}\n", "--config", str(config), "--lines", "2", "2")
            self.assertEqual(result.stdout, b"a{\n    x = 1\n}\n")
        for text, status in [("x=1", 1), ("x = 1", 0), ("x=", 2)]:
            check = cli(text, "--check")
            self.assertEqual(check.returncode, status)
            self.assertEqual(check.stdout, b"")

    def test_reject_invalid(self):
        for text in ["}", "a{", "x=call()", r'x="\q"', 'x="', "x=1\ry=2"]:
            with self.assertRaises(ValueError):
                format_code(text)
        self.assertEqual(cli("x=1\ny=").stdout, b"")

    def test_large_document(self):
        source = "a{\nx=-2 # note\n}\n" * 5000
        start = time.perf_counter()
        output = format_code(source)
        print(f"15000 lines: {time.perf_counter() - start:.4f}s")
        self.assertEqual(output, "a {\n  x = -2  # note\n}\n" * 5000)
        self.assertEqual(format_code(output), output)


if __name__ == "__main__":
    unittest.main()
