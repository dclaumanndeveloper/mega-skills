import unittest
from timeit import repeat

from vm import HEADER, compile_source, disassemble, encode, run, verify


class Machine(unittest.TestCase):
    def test_compiler(self):
        for expr in ["2+3*x", "-x*(x-2)", "x-x-1", "7"]:
            for value in (-5, 0, 4, 2**64-1):
                env = {"x": value}
                blob = compile_source(expr, env)
                from compiler import compile_expression, execute
                self.assertEqual(run(blob), execute(compile_expression(expr, env), env))
        with self.assertRaises(ValueError):
            compile_source("x", {"x": True})

    def test_branch_and_trace(self):
        for flag, expected in [(0, 7), (1, 2)]:
            blob = encode([("PUSH", flag), ("JZ", 4), ("PUSH", 2), ("JMP", 5),
                           ("PUSH", 7), ("RET", 0)])
            trace = []
            self.assertEqual(run(blob, trace), expected)
            self.assertEqual(trace[-1], (5, "RET", 1, 0))
            self.assertIn("0001 JZ 4", disassemble(blob))

    def test_collection_preserves_caller(self):
        rows = [("PUSH", 10), ("CALL", 4), ("ADD", 0), ("RET", 0),
                ("PUSH", 3)] + [("NEG", 0)] * 300 + [("RET", 0)]
        self.assertEqual(run(encode(rows)), 13)

    def test_reject_before_dispatch(self):
        for blob in [b"MSV2" + bytes(10), HEADER + bytes(9), HEADER + bytes([255])*10,
                     encode([("ADD", 0)]), encode([("PUSH", 1)]), encode([("JMP", -1)]),
                     encode([("PUSH", 0), ("JZ", 3), ("PUSH", 1), ("JMP", 3)])]:
            trace = []
            with self.assertRaises(ValueError):
                run(blob, trace)
            self.assertEqual(trace, [])

    def test_limits(self):
        with self.assertRaisesRegex(ValueError, "instruction limit"):
            run(encode([("JMP", 0)]))
        with self.assertRaisesRegex(ValueError, "call limit"):
            run(encode([("CALL", 0), ("RET", 0)]))
        with self.assertRaisesRegex(ValueError, "heap limit"):
            run(encode(([("PUSH", 1)] * 63 + [("CALL", 0)] + [("ADD", 0)] * 63 + [("RET", 0)])))
        with self.assertRaisesRegex(ValueError, "integer limit"):
            run(compile_source("x*x*x*x*x", {"x": 2**63}))


if __name__ == "__main__":
    sample = compile_source("2+3*x", {"x": 4})
    print("Best seconds per 1000 verify + run:", min(repeat(lambda: run(sample), number=1000, repeat=3)))
    unittest.main()
