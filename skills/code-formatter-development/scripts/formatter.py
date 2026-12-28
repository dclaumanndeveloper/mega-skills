"""Format a line-based DSL with named blocks, assignments and # comments."""
import argparse
import json
from pathlib import Path
import re
import sys

LINE = re.compile(
    r'[ \t]*(?:(?P<name>[A-Za-z_]\w*)[ \t]*(?:'
    r'(?P<open>\{)|=[ \t]*(?P<value>"(?:[^"\\]|\\.)*"|-?[0-9]+))'
    r'|(?P<close>\}))?[ \t]*(?P<comment>#.*)?', re.ASCII)


def format_code(text, indent=2, span=None):
    if not 1 <= indent <= 8:
        raise ValueError("indent must be 1..8")
    lines = text.split("\n")
    if span and not 1 <= span[0] <= span[1] <= len(lines) - int(text.endswith("\n")):
        raise ValueError("invalid line range")
    depth = 0
    result = []
    for number, raw in enumerate(lines, 1):
        cr = "\r" if raw.endswith("\r") and number < len(lines) else ""
        line = raw.removesuffix(cr)
        match = LINE.fullmatch(line.lstrip(" \t"))
        if not match or "\r" in line:
            raise ValueError(f"invalid syntax at line {number}")
        name, opening, value, closing, comment = match.groups()
        if closing:
            depth -= 1
            if depth < 0:
                raise ValueError(f"unexpected closing brace at line {number}")
        if value and value.startswith('"'):
            json.loads(value)  # Validate escapes without rewriting the literal.
        if not span or span[0] <= number <= span[1]:
            code = closing or (f"{name} {opening}" if opening else
                               f"{name} = {value}" if name else "")
            if comment:
                code += ("  " if code else "") + comment
            raw = (" " * (depth * indent) + code if code else "") + cr
        result.append(raw)
        if opening:
            depth += 1
            if depth > 128:
                raise ValueError("nesting limit exceeded")
    if depth:
        raise ValueError("unclosed block")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--indent", type=int)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--lines", nargs=2, type=int)
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf8")) if args.config else {}
        if not isinstance(config, dict) or set(config) - {"indent"} or type(config.get("indent", 2)) is not int:
            raise ValueError("expected an object with integer indent")
        source = sys.stdin.buffer.read().decode("utf8")
        indent = args.indent if args.indent is not None else config.get("indent", 2)
        output = format_code(source, indent, args.lines)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.check:
        return int(output != source)
    sys.stdout.buffer.write(output.encode("utf8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
