"""Executable reference acceptance tests, standard library only."""
import ast
import operator
import random
import unittest

from compiler import Diagnostic, compile_expression, execute


def reference(source, bindings):
    """Independent syntax parser and evaluator for the common subset."""
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.Name):
            return bindings[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return operator.neg(visit(node.operand))
        if isinstance(node, ast.BinOp):
            op = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}
            return op[type(node.op)](visit(node.left), visit(node.right))
        raise AssertionError("unsupported reference node")
    return visit(ast.parse(source, mode="eval").body)


class CompilerTests(unittest.TestCase):
    def test_emission_and_spans(self):
        program = compile_expression("2 + 3 * x", {"x"})
        self.assertEqual([(x.opcode, x.operand, x.span) for x in program], [
            ("PUSH", 2, (0, 1)), ("PUSH", 3, (4, 5)), ("LOAD", "x", (8, 9)),
            ("MUL", None, (6, 7)), ("ADD", None, (2, 3)),
        ])
        self.assertEqual(execute(program, {"x": 4}), 14)
        self.assertEqual(compile_expression("2 + 3 * x", {"x"}), program)

    def test_operators(self):
        for source, value in [("8-3-2", 3), ("(2+3)*4", 20),
                              ("-2*3", -6), ("--2", 2), ("3*-x", -12)]:
            with self.subTest(source=source):
                self.assertEqual(execute(compile_expression(source, {"x"}), {"x": 4}), value)

    def test_negative_diagnostics(self):
        for source, expected in [
            ("2 / 3", ("INVALID_CHAR", (2, 3))),
            ("2 +", ("EXPECTED_ATOM", (3, 3))),
            ("(2 + 3", ("EXPECTED_CLOSE", (6, 6))),
            ("x y", ("TRAILING_TOKEN", (2, 3))),
            ("2+unknown", ("UNKNOWN_NAME", (2, 9))),
            ("01", ("INVALID_INTEGER", (0, 2))),
            ("", ("EXPECTED_ATOM", (0, 0))),
            ("\n 1 + z", ("UNKNOWN_NAME", (6, 7))),
        ]:
            with self.subTest(source=source), self.assertRaises(Diagnostic) as error:
                compile_expression(source, {"x"})
            self.assertEqual((error.exception.code, error.exception.span), expected)

    def test_limits_and_bindings(self):
        for source, code in [(" " * 1025, "INPUT_LIMIT"), ("-" * 129 + "1", "TOKEN_LIMIT")]:
            with self.assertRaises(Diagnostic) as error:
                compile_expression(source)
            self.assertEqual(error.exception.code, code)
        for binding in [{}, {"x": True}, {"x": 1 << 65}]:
            with self.assertRaises(Diagnostic) as error:
                execute(compile_expression("x", {"x"}), binding)
            self.assertEqual(error.exception.code, "INVALID_BINDING")

    def test_differential_generated_cases(self):
        rng = random.Random(17)

        def generate(depth):
            if not depth or rng.randrange(3) == 0:
                return rng.choice(["x", "y", str(rng.randrange(20))])
            if rng.randrange(4) == 0:
                return "-(" + generate(depth - 1) + ")"
            return "(" + generate(depth - 1) + rng.choice("+-*") + generate(depth - 1) + ")"

        for _ in range(200):
            source = generate(3)
            bindings = {"x": rng.randrange(-10, 11), "y": rng.randrange(-10, 11)}
            with self.subTest(source=source, bindings=bindings):
                self.assertEqual(execute(compile_expression(source, bindings), bindings),
                                 reference(source, bindings))


if __name__ == "__main__":
    unittest.main(verbosity=2)
