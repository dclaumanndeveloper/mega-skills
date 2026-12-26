"""Exercise the actual native artifact and test the wrapper's ABI guard."""
import ctypes
import os
from pathlib import Path
import random
import sys
import unittest
from unittest.mock import patch

from binding import CheckedFFI, MAX_I64, MIN_I64

if sys.platform == "win32":
    filename = "checked_ffi.dll"
elif sys.platform == "darwin":
    filename = "libchecked_ffi.dylib"
else:
    filename = "libchecked_ffi.so"

root = Path(__file__).resolve().parent
target = Path(os.environ.get("CARGO_TARGET_DIR", root / "target"))
LIB = target / "debug" / filename


class NativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binding = CheckedFFI(LIB)

    def test_abi(self):
        self.assertEqual(self.binding._lib.checked_ffi_abi_version(), 1)

    def test_signed_limits(self):
        for a, b, expected in [(2, -3, -1), (MAX_I64, 0, MAX_I64),
                               (MIN_I64, 0, MIN_I64), (MIN_I64, MAX_I64, -1)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(self.binding.add(a, b), expected)

    def test_overflow_both_directions(self):
        for a, b in [(MAX_I64, 1), (MIN_I64, -1)]:
            with self.assertRaisesRegex(OverflowError, "native addition"):
                self.binding.add(a, b)

    def test_bad_python_inputs(self):
        for value in (True, 1.5, "2", None):
            with self.assertRaises(TypeError):
                self.binding.add(value, 0)
        for value in (MAX_I64 + 1, MIN_I64 - 1):
            with self.assertRaisesRegex(OverflowError, "input"):
                self.binding.add(0, value)

    def test_raw_null_and_unchanged_output(self):
        raw = self.binding._lib.checked_ffi_add
        self.assertEqual(raw(1, 2, None), 1)
        out = ctypes.c_int64(123)
        self.assertEqual(raw(MAX_I64, 1, ctypes.byref(out)), 2)
        self.assertEqual(out.value, 123)
        self.assertEqual(raw(-5, 7, ctypes.byref(out)), 0)
        self.assertEqual(out.value, 2)

    def test_generated_cases(self):
        rng = random.Random(42)
        for _ in range(500):
            a, b = (rng.randint(MIN_I64, MAX_I64) for _ in range(2))
            expected = a + b
            if MIN_I64 <= expected <= MAX_I64:
                self.assertEqual(self.binding.add(a, b), expected)
            else:
                with self.assertRaises(OverflowError):
                    self.binding.add(a, b)

    def test_missing_library(self):
        with self.assertRaises(FileNotFoundError):
            CheckedFFI(LIB.with_name("nonexistent-checked-ffi-library"))

    def test_abi_mismatch_is_rejected_before_binding(self):
        # Simulate a library with a different ABI, not a different compiled artifact.
        with patch("binding.ctypes.CDLL") as loader:
            loader.return_value.checked_ffi_abi_version.return_value = 2
            with self.assertRaisesRegex(RuntimeError, "unsupported native ABI 2"):
                CheckedFFI(LIB)
            loader.return_value.checked_ffi_add.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
