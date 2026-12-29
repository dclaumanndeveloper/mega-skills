from pathlib import Path
import random
import subprocess
import tempfile
import unittest

from native import build, compiler, lower


def run(folder, arg):
    return subprocess.run([folder / "program", str(arg)], capture_output=True, text=True, timeout=5)


class NativeTests(unittest.TestCase):
    def test_differential(self):
        rng = random.Random(12)
        with tempfile.TemporaryDirectory() as tmp:
            for i, expr in enumerate(["42", "x", "2+3*x", "-(x-1)*(x+7)", "x*x-x*3+999999999999"]):
                ir = compiler.compile_expression(expr, {"x"})
                folder = Path(tmp, str(i))
                build(expr, folder)
                for name in ("compute.s", "compute.o", "program"):
                    self.assertGreater((folder / name).stat().st_size, 0)
                for x in [0, -1, 1] + [rng.randint(-10000, 10000) for _ in range(7)]:
                    result = run(folder, x)
                    self.assertEqual(result.returncode, 0)
                    self.assertEqual(int(result.stdout), compiler.execute(ir, {"x": x}))

    def test_overflow_and_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp, "checked")
            build("(x+1)-1", folder)
            self.assertEqual(run(folder, 2**63-1).returncode, 2)
            self.assertEqual(run(folder, 2**63).returncode, 1)
            self.assertEqual(run(folder, "1x").returncode, 1)
            self.assertEqual(int(run(folder, -2**63).stdout), -2**63)
            with self.assertRaises(FileExistsError):
                build("0", folder)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            lower(compiler.compile_expression("y", {"y"}))
        with self.assertRaises(ValueError):
            lower([])


if __name__ == "__main__":
    unittest.main()
