"""Local integer REPL. Python 3.10+, no evaluation of Python code."""
import argparse
import ast
import operator
import re
import sys
import time

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.FloorDiv: operator.floordiv}
COMMANDS = (":vars", ":cancel", ":reset", ":quit")


class Session:
    def __init__(self):
        self.values = {}
        self.pending = ""

    def complete(self, prefix):
        return sorted(k for k in (*COMMANDS, *self.values) if k.startswith(prefix))

    def submit(self, line):
        source, self.pending = self.pending + line, ""
        if line in (":reset", ":cancel"):
            if line == ":reset":
                self.values.clear()
            return "ok"
        if line == ":vars":
            return str(self.values)
        if len(source) > 512 or not re.fullmatch(r"[a-zA-Z_0-9=+*/() \t\n-]+", source):
            raise ValueError("invalid input or too long")
        depth = 0
        for char in source:
            depth += (char == "(") - (char == ")")
            if not 0 <= depth <= 16:
                raise ValueError("invalid nesting")
        if depth:
            self.pending = source + "\n"
            return None
        deadline = time.monotonic() + 0.1
        tree = ast.parse(source.strip())
        if len(tree.body) != 1 or sum(1 for _ in ast.walk(tree)) > 64:
            raise ValueError("expected one small expression or assignment")
        stmt = tree.body[0]
        name = None
        if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
            name = stmt.targets[0].id
            if name not in self.values and len(self.values) >= 32:
                raise ValueError("variable limit")
        elif not isinstance(stmt, ast.Expr):
            raise ValueError("unsupported statement")

        def integer(node):
            if time.monotonic() > deadline:
                raise ValueError("time limit")
            if isinstance(node, ast.Constant) and type(node.value) is int:
                value = node.value
            elif isinstance(node, ast.Name) and node.id in self.values:
                value = self.values[node.id]
            elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
                value = -integer(node.operand)
            elif isinstance(node, ast.BinOp) and type(node.op) in OPS:
                value = OPS[type(node.op)](integer(node.left), integer(node.right))
            else:
                raise ValueError("unknown name or unsupported expression")
            if value.bit_length() > 128:
                raise ValueError("integer limit")
            return value

        result = integer(stmt.value)
        if name:
            self.values[name] = result
        return str(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--history", help="opt in to a private local readline history file")
    args = parser.parse_args()
    tty = sys.stdin.isatty()
    session = Session()
    if tty:
        import readline
        readline.set_completer_delims(" \t+-*/()=")
        readline.set_completer(lambda text, i: dict(enumerate(session.complete(text))).get(i))
        readline.parse_and_bind("tab: complete")
        readline.set_auto_history(False)
        if args.history:
            import os
            import stat
            fd = os.open(args.history, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
                parser.error("history must be a private regular file")
            if info.st_size > 210000 or info.st_nlink != 1:
                parser.error("oversized or shared history")
            history = os.fdopen(fd, "r+", encoding="utf8")
            for item in history.read().splitlines()[-100:]:
                if item.isascii() and item.isprintable() and 0 < len(item) <= 512:
                    readline.add_history(item)
    elif args.history:
        parser.error("history requires a terminal")
    while True:
        try:
            if tty:
                line = input("... " if session.pending else ">>> ")
            else:
                line = sys.stdin.readline(514)
                if not line:
                    break
                if len(line) > 513:
                    sys.exit("line too long")
                line = line.rstrip("\n")
            if line == ":quit":
                break
            result = session.submit(line)
            if result is not None:
                print(result, flush=True)
            if tty and line and not line.startswith(" "):
                readline.add_history(line)
                if readline.get_current_history_length() > 100:
                    readline.remove_history_item(0)
        except EOFError:
            break
        except KeyboardInterrupt:
            session.submit(":cancel")
            print()
        except (SyntaxError, ValueError, ZeroDivisionError) as error:
            print(f"error: {error}", file=sys.stderr)
    if args.history:
        with history:
            history.seek(0)
            history.truncate()
            for index in range(1, readline.get_current_history_length() + 1):
                print(readline.get_history_item(index), file=history)


if __name__ == "__main__":
    main()
