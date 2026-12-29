import random
import unittest
from unittest.mock import patch

from jit import Runtime, vm, wasm


class JitTests(unittest.TestCase):
    def test_promotion_and_eviction(self):
        rt = Runtime(capacity=1)
        program = vm.encode([("PUSH", 7), ("PUSH", 6), ("MUL", 0), ("RET", 0)])
        for mode in ("cold", "cold", "jit", "jit"):
            self.assertEqual(rt.run(program), 42)
            self.assertEqual(rt.mode, mode)
        self.assertEqual(rt.compilations, 1)
        rt.run(vm.encode([("PUSH", 0), ("RET", 0)]))
        self.assertNotIn(program, rt.entries)

    def test_differential(self):
        rng = random.Random(73)
        rt = Runtime(threshold=1)
        for _ in range(40):
            rows = [("PUSH", rng.randint(-50, 50)), ("NEG", 0)]
            for _ in range(6):
                rows.extend([("PUSH", rng.randint(-9, 9)), (rng.choice(list(vm.MATH)), 0)])
            blob = vm.encode(rows + [("RET", 0)])
            self.assertEqual(rt.run(blob), vm.run(blob))
            self.assertEqual(rt.mode, "jit")

    def test_fallback(self):
        rt = Runtime(threshold=1)
        for rows in [[("CALL", 2), ("RET", 0), ("PUSH", 5), ("RET", 0)],
                     [("PUSH", 2**62), ("PUSH", 2), ("MUL", 0), ("NEG", 0), ("RET", 0)],
                     [("PUSH", 2**63), ("RET", 0)]]:
            blob = vm.encode(rows)
            self.assertEqual(rt.run(blob), vm.run(blob))
            self.assertEqual(rt.mode, "fallback")
        with self.assertRaisesRegex(ValueError, "instruction limit"):
            rt.run(vm.encode([("JMP", 0)]))
        with self.assertRaisesRegex(ValueError, "integer limit"):
            rt.run(vm.encode([("PUSH", 2**63)]*5 + [("MUL", 0)]*4 + [("RET", 0)]))

    def test_invalid_and_backend_failure(self):
        rt = Runtime(threshold=1)
        with self.assertRaises(ValueError):
            rt.run(vm.encode([("ADD", 0), ("RET", 0)]))
        self.assertFalse(rt.entries)
        with patch.object(rt, "build", side_effect=wasm.WasmtimeError("unavailable")):
            self.assertEqual(rt.run(vm.encode([("PUSH", 3), ("RET", 0)])), 3)
            self.assertEqual(rt.mode, "fallback")


if __name__ == "__main__":
    unittest.main()
