from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from assembler import assemble, link, vm


class LinkerTests(unittest.TestCase):
    def test_cli(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "program.msv")
            cmd = [sys.executable, "assembler.py", "main.asm", "math.asm", "-o", path, "--run"]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=5)
            self.assertEqual(result.stdout, "42\n")
            blob = path.read_bytes()
            self.assertEqual(vm.verify(blob)[2], ("CALL", 6))
            self.assertEqual(vm.run(blob), 42)
            self.assertNotEqual(subprocess.run(cmd, capture_output=True, timeout=5).returncode, 0)
            self.assertEqual(path.read_bytes(), blob)

    def test_local_names_and_relocation(self):
        a = assemble("a", ".import f\nCALL f\nlocal:\nRET")
        b = assemble("b", ".export f\nf:\nJMP local\nlocal:\nPUSH -3\nRET")
        blob = link([a, b])
        self.assertEqual(blob, link([a, b]))
        self.assertEqual(vm.verify(blob)[2], ("JMP", 3))
        self.assertEqual(vm.run(blob), -3)

    def test_diagnostics(self):
        for source, line in [("x:\nx:\nRET", 2), ("PUSH 2\nJMP missing", 2),
                             ("; comment\nADD\nRET", 2), ("PUSH 1", 1),
                             ("PUSH 18446744073709551616\nRET", 1),
                             ("PUSH 1\nRET\nend:", 3), ("PUSH 1\nRET 2", 2),
                             (".import other\nPUSH 1\nRET", 1)]:
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, f"bad:{line}:"):
                link([assemble("bad", source)])

    def test_visibility(self):
        src = ".export f\nf:\nPUSH 1\nRET"
        with self.assertRaisesRegex(ValueError, "b:1: missing or duplicate export"):
            link([assemble("a", src), assemble("b", src)])
        with self.assertRaisesRegex(ValueError, "a:1: unknown target"):
            link([assemble("a", "CALL f\nRET"), assemble("b", src)])


if __name__ == "__main__":
    unittest.main()
