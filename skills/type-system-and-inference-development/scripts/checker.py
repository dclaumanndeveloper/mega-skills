"""Static checking for the sibling compiler. No source execution during inference."""
from dataclasses import dataclass
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2] / "compiler-and-transpiler-development" / "scripts"
if not (ROOT / "compiler.py").is_file():
    sys.exit("Install compiler-and-transpiler-development alongside this skill.")
sys.path.insert(0, str(ROOT))
import compiler as core


@dataclass(frozen=True)
class Type:
    name: str
    args: tuple = ()

    def __str__(self):
        return self.name + ("<" + ", ".join(map(str, self.args)) + ">" if self.args else "")


INT, BOOL = Type("Int"), Type("Bool")


class Variable:
    def __repr__(self):
        return "?"


class Solver:
    def __init__(self):
        self.bindings = {}

    def resolve(self, t):
        if isinstance(t, Variable):
            return self.resolve(self.bindings[t]) if t in self.bindings else t
        return Type(t.name, tuple(self.resolve(arg) for arg in t.args))

    def occurs(self, var, t):
        return var is t or (isinstance(t, Type) and any(self.occurs(var, a) for a in t.args))

    def unify(self, expected, actual):
        left, right = self.resolve(expected), self.resolve(actual)
        if left == right:
            return
        if isinstance(left, Variable):
            if self.occurs(left, right):
                raise ValueError("recursive type")
            self.bindings[left] = right
        elif isinstance(right, Variable):
            self.unify(right, left)
        elif left.name != right.name or len(left.args) != len(right.args):
            raise ValueError(f"expected {left}, got {right}")
        else:
            for a, b in zip(left.args, right.args):
                self.unify(a, b)


def check_call(signature, arguments):
    """Each signature factory produces fresh variables for one polymorphic call."""
    params, result = signature()
    if len(params) != len(arguments):
        raise ValueError("wrong argument count")
    solver = Solver()
    for param, arg in zip(params, arguments):
        solver.unify(param, arg)
    return solver.resolve(result)


def identity():
    t = Variable()
    return (t,), t


class Parser(core.Parser):
    def unary(self):
        if self.peek().text == "id" and self.tokens[self.i + 1].text == "(":
            token = self.take()
            return core.Node("identity", token, (super().unary(),))
        return super().unary()


class TypeDiagnostic(ValueError):
    def __init__(self, token, message):
        self.span = token.start, token.end
        self.code = "TYPE_MISMATCH"
        super().__init__(message)


def analyze(source, declarations, *, integer_target=False):
    root = Parser(source).parse()
    env = {name: Variable() if t is None else t for name, t in declarations.items()}
    solver = Solver()

    def require_integer(node, actual):
        try:
            solver.unify(INT, actual)
        except ValueError as error:
            raise TypeDiagnostic(node.token, f"{error}. Use an integer operand or explicit conversion.") from error

    def visit(node):
        token = node.token
        if node.kind == "name":
            if token.text not in env:
                raise core.Diagnostic("UNKNOWN_NAME", token.start, token.end)
            return env[token.text], node
        if node.kind == "identity":
            actual, child = visit(node.children[0])
            return check_call(identity, (actual,)), child
        children = []
        for child in node.children:
            actual, lowered = visit(child)
            require_integer(lowered, actual)
            children.append(lowered)
        return INT, core.Node(node.kind, token, tuple(children))

    result, tree = visit(root)
    if integer_target:
        require_integer(tree, result)
    return solver.resolve(result), {k: solver.resolve(t) for k, t in env.items()}, tree


def compile_checked(source, declarations):
    _, env, tree = analyze(source, declarations, integer_target=True)
    return core.lower_expression(tree, env.keys())


def diagnostics(source, declarations):
    """LSP Diagnostic[] for clients using UTF-16 positions."""
    def position(offset):
        lines = re.split(r"\r\n?|\n", source[:offset])
        return dict(line=len(lines)-1, character=len(lines[-1].encode("utf-16-le"))//2)

    try:
        analyze(source, declarations, integer_target=True)
    except (TypeDiagnostic, core.Diagnostic) as error:
        start, end = error.span
        return [dict(range=dict(start=position(start), end=position(end)),
                     severity=1, code=error.code, source="ms-types", message=str(error))]
    return []


def publish(notify, uri, version, source, declarations):
    """Use the host server's notification transport, including empty results."""
    notify("textDocument/publishDiagnostics", {
        "uri": uri, "version": version, "diagnostics": diagnostics(source, declarations)
    })


if __name__ == "__main__":
    code = compile_checked("id(x) * 6", {"x": None})
    print(core.execute(code, {"x": 7}))
    print(diagnostics("1 + flag", {"flag": BOOL}))
