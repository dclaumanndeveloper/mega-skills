"""Tiny integer expression compiler. No source is passed to eval or exec.

expr := term (("+" | "-") term)*
term := unary ("*" unary)*
unary := "-" unary | atom
atom := INTEGER | NAME | "(" expr ")"

INTEGER is 0 or a nonzero ASCII digit followed by ASCII digits (no leading
zeroes); NAME is an ASCII identifier. Spans are half-open character offsets
in the original source, not byte offsets or a standard source-map format.
"""
from dataclasses import dataclass
import re


class Diagnostic(ValueError):
    def __init__(self, code, start, end):
        super().__init__(f"{code} [{start}, {end})")
        self.code, self.span = code, (start, end)


@dataclass(frozen=True)
class Token:
    text: str
    start: int
    end: int


@dataclass(frozen=True)
class Node:
    kind: str
    token: Token
    children: tuple = ()


TOKEN = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|[0-9]+|[+*()-]|[ \t\n\r]+")


def lex(source):
    if len(source) > 1024:
        raise Diagnostic("INPUT_LIMIT", 1024, len(source))
    out = []
    pos = 0
    while pos < len(source):
        match = TOKEN.match(source, pos)
        if not match:
            raise Diagnostic("INVALID_CHAR", pos, pos + 1)
        content = match.group()
        if not content.isspace():
            if content.isdigit() and (len(content) > 12 or
                                      len(content) > 1 and content.startswith("0")):
                raise Diagnostic("INVALID_INTEGER", pos, match.end())
            out.append(Token(content, pos, match.end()))
            if len(out) > 128:
                raise Diagnostic("TOKEN_LIMIT", pos, match.end())
        pos = match.end()
    return out + [Token("", pos, pos)]


class Parser:
    def __init__(self, source):
        self.tokens = lex(source)
        self.i = 0

    def peek(self):
        return self.tokens[self.i]

    def take(self):
        token = self.peek()
        self.i += 1
        return token

    def parse(self):
        root = self.expr()
        token = self.peek()
        if token.text:
            raise Diagnostic("TRAILING_TOKEN", token.start, token.end)
        return root

    def expr(self):
        node = self.term()
        while self.peek().text in ("+", "-"):
            op = self.take()
            node = Node(op.text, op, (node, self.term()))
        return node

    def term(self):
        node = self.unary()
        while self.peek().text == "*":
            op = self.take()
            node = Node("*", op, (node, self.unary()))
        return node

    def unary(self):
        token = self.peek()
        if token.text == "-":
            self.take()
            return Node("neg", token, (self.unary(),))
        if token.text == "(":
            self.take()
            node = self.expr()
            close = self.peek()
            if close.text != ")":
                raise Diagnostic("EXPECTED_CLOSE", close.start, close.end)
            self.take()
            return node
        if token.text.isdigit():
            return Node("const", self.take())
        if token.text and (token.text[0].isalpha() or token.text[0] == "_"):
            return Node("name", self.take())
        raise Diagnostic("EXPECTED_ATOM", token.start, token.end)


@dataclass(frozen=True)
class Instruction:
    opcode: str
    operand: str | int | None
    span: tuple[int, int]


def compile_expression(source, names=()):
    """Parse and lower to an immutable stack instruction sequence."""
    return lower_expression(Parser(source).parse(), names)


def lower_expression(root, names=()):
    """Lower a parsed integer tree after optional external semantic checks."""
    names = set(names)
    out = []

    def lower(node):
        token = node.token
        span = (token.start, token.end)
        for child in node.children:
            lower(child)
        if node.kind == "name":
            if token.text not in names:
                raise Diagnostic("UNKNOWN_NAME", *span)
            out.append(Instruction("LOAD", token.text, span))
        elif node.kind == "const":
            out.append(Instruction("PUSH", int(token.text), span))
        else:
            opcode = {"neg": "NEG", "+": "ADD", "-": "SUB", "*": "MUL"}[node.kind]
            out.append(Instruction(opcode, None, span))
    lower(root)
    return tuple(out)


def execute(program, bindings):
    """Execute compiler-produced instructions only; reject invalid bindings."""
    stack = []
    for ins in program:
        op = ins.opcode
        if op == "LOAD":
            value = bindings.get(ins.operand)
            if type(value) is not int or value.bit_length() > 64:
                raise Diagnostic("INVALID_BINDING", *ins.span)
            stack.append(value)
        elif op == "PUSH":
            stack.append(ins.operand)
        elif op == "NEG":
            stack.append(-stack.pop())
        elif op in ("ADD", "SUB", "MUL"):
            right, left = stack.pop(), stack.pop()
            stack.append(left + right if op == "ADD" else
                         left - right if op == "SUB" else left * right)
        else:
            raise ValueError("unknown opcode")
    if len(stack) != 1:
        raise ValueError("invalid stack shape")
    return stack[0]
