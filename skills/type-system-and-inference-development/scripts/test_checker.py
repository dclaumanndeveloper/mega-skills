import unittest
from unittest.mock import patch

from checker import (INT, BOOL, Solver, Type, Variable, TypeDiagnostic, analyze,
                     check_call, compile_checked, core, diagnostics, identity, publish)


class CheckerTests(unittest.TestCase):
    def test_inference_and_execution(self):
        source = "-id(id(x)) + 5 * x"
        result, env, _ = analyze(source, {"x": None})
        self.assertEqual((result, env), (INT, {"x": INT}))
        code = compile_checked(source, {"x": None})
        self.assertEqual(core.execute(code, {"x": 3}), 12)
        self.assertEqual(diagnostics(source, {"x": INT}), [])

    def test_reject_before_lowering(self):
        with patch.object(core, "lower_expression") as lower:
            for source in ["flag", "1 + flag", "-id(flag)", "flag * 3"]:
                with self.assertRaises(TypeDiagnostic):
                    compile_checked(source, {"flag": BOOL})
            lower.assert_not_called()
        self.assertEqual(analyze("id(flag)", {"flag": BOOL})[0], BOOL)

    def test_generic_constraints(self):
        def same_pair():
            t = Variable()
            return (t, t), Type("Pair", (t, t))
        for t in [INT, BOOL]:
            self.assertEqual(check_call(identity, (t,)), t)
            self.assertEqual(check_call(same_pair, (t, t)), Type("Pair", (t, t)))
        with self.assertRaisesRegex(ValueError, "expected Int"):
            check_call(same_pair, (INT, BOOL))
        with self.assertRaisesRegex(ValueError, "argument count"):
            check_call(identity, ())

    def test_occurs_check(self):
        a, b = Variable(), Variable()
        solver = Solver()
        solver.unify(a, b)
        with self.assertRaisesRegex(ValueError, "recursive"):
            solver.unify(b, Type("List", (a,)))

    def test_publish_and_clear(self):
        messages = []
        uri = "file:///example.expr"
        for version, t in enumerate([BOOL, INT], 1):
            publish(lambda method, params: messages.append((method, params)),
                    uri, version, "x+1", {"x": t})
        self.assertEqual(messages[0][0], "textDocument/publishDiagnostics")
        self.assertEqual(messages[0][1]["diagnostics"][0]["code"], "TYPE_MISMATCH")
        self.assertEqual(messages[1][1], dict(uri=uri, version=2, diagnostics=[]))

    def test_lsp(self):
        issue, = diagnostics("1 +\r\n id(flag)", {"flag": BOOL})
        self.assertEqual(issue["range"], {"start": {"line": 1, "character": 4},
                                          "end": {"line": 1, "character": 8}})
        self.assertIn("expected Int, got Bool", issue["message"])
        self.assertEqual(diagnostics("z", {})[0]["code"], "UNKNOWN_NAME")
        self.assertEqual(diagnostics("1+😀", {})[0]["range"]["end"]["character"], 4)


if __name__ == "__main__":
    unittest.main()
