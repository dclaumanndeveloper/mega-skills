import random
import unittest
from optimizer import optimize, vm


class Optimization(unittest.TestCase):
    def check(self, blob):
        result = optimize(blob)
        self.assertEqual(vm.run(result.blob), vm.run(blob))
        self.assertEqual(optimize(result.blob).blob, result.blob)
        self.assertLessEqual(len(result.blob), len(blob))
        return result

    def test_compiler_and_value_numbering(self):
        blob = vm.compile_source("(x+2)*(x+2)", {"x": 5})
        result = self.check(blob)
        self.assertEqual(result.definitions[-1].inputs, (2, 2))
        self.assertEqual(vm.verify(result.blob), [("PUSH", 49), ("RET", 0)])

    def test_differential(self):
        rng = random.Random(17)
        for _ in range(100):
            rows = [("PUSH", rng.randint(-99, 99)), ("NEG", 0)]
            for _ in range(10):
                rows.extend([("PUSH", rng.randint(-5, 5)), (rng.choice(list(vm.MATH)), 0)])
            self.check(vm.encode(rows + [("RET", 0)]))

    def test_branch_and_call(self):
        for flag in (0, 1):
            blob = vm.encode([("PUSH", flag), ("JZ", 4), ("CALL", 6), ("RET", 0),
                              ("PUSH", 9), ("RET", 0), ("PUSH", 7), ("RET", 0)])
            result = self.check(blob)
            self.assertEqual(6 in result.path, bool(flag))
            self.assertEqual(result.reason, "folded")

    def test_bounded_loop(self):
        blob = vm.encode([("PUSH", 1), ("JZ", 4), ("PUSH", 0), ("JMP", 1),
                          ("PUSH", 9), ("RET", 0)])
        self.assertEqual(self.check(blob).path, (0, 1, 2, 3, 1, 4, 5))

    def test_preserve_limits(self):
        for rows, error in [
            ([("JMP", 0)], "instruction limit"),
            ([("CALL", 0), ("RET", 0)], "call limit"),
            ([("PUSH", 2**63)]*5 + [("MUL", 0)]*4 + [("PUSH", 0), ("MUL", 0), ("RET", 0)], "integer limit"),
        ]:
            blob = vm.encode(rows)
            self.assertEqual(optimize(blob).blob, blob)
            with self.assertRaisesRegex(ValueError, error):
                vm.run(blob)
        self.assertEqual(self.check(vm.compile_source("x*x", {"x": 2**40})).reason, "wide result")
        with self.assertRaises(ValueError):
            optimize(vm.encode([("ADD", 0), ("RET", 0)]))


if __name__ == "__main__":
    unittest.main()
