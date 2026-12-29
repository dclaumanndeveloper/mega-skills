"""Lower integer stack IR to checked C temporaries and use a trusted GCC driver."""
import argparse
from pathlib import Path
import subprocess
import sys

COMPILER = Path(__file__).resolve().parents[2] / "compiler-and-transpiler-development" / "scripts"
if not (COMPILER / "compiler.py").is_file():
    sys.exit("Install compiler-and-transpiler-development alongside this skill.")
sys.path.insert(0, str(COMPILER))
import compiler

OPS = {"ADD": "add", "SUB": "sub", "MUL": "mul", "NEG": "sub"}


def lower(program):
    lines = ["#include <stdint.h>", "int compute(int64_t x, int64_t *out) {", "    (void)x;"]
    stack = []
    for i, ins in enumerate(program):
        op = ins.opcode
        dest = f"v{i}"
        if op == "LOAD" and ins.operand == "x":
            stack.append("x")
        elif op == "PUSH" and type(ins.operand) is int and 0 <= ins.operand < 2**63:
            stack.append(f"INT64_C({ins.operand})")
        elif op in OPS and len(stack) >= (1 if op == "NEG" else 2):
            right = stack.pop()
            left = "INT64_C(0)" if op == "NEG" else stack.pop()
            lines.append(f"    int64_t {dest};")
            lines.append(f"    if (__builtin_{OPS[op]}_overflow({left}, {right}, &{dest})) return 2;")
            stack.append(dest)
        else:
            raise ValueError(f"unsupported IR at {ins.span}")
    if len(stack) != 1:
        raise ValueError("invalid stack shape")
    return "\n".join(lines + [f"    *out = {stack[0]};", "    return 0;", "}", ""])


def build(expression, folder, cc="gcc", level="2"):
    if level not in ("0", "2"):
        raise ValueError("expected optimization level 0 or 2")
    source = lower(compiler.compile_expression(expression, {"x"}))
    folder = Path(folder).resolve()
    folder.mkdir()
    (folder / "compute.c").write_text(source, encoding="ascii")
    driver = Path(__file__).resolve().with_name("driver.c")
    for args in [
        ["-std=c11", "-Wall", "-Wextra", "-Werror", "-O" + level, "-S", "compute.c", "-o", "compute.s"],
        ["-c", "compute.s", "-o", "compute.o"],
        ["-std=c11", "-O2", str(driver), "compute.o", "-o", "program"],
    ]:
        subprocess.run([cc, *args], cwd=folder, check=True, timeout=30)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("expression")
    parser.add_argument("directory")
    parser.add_argument("--cc", default="gcc")
    parser.add_argument("-O", default="2", choices=["0", "2"])
    args = parser.parse_args()
    build(args.expression, args.directory, args.cc, args.O)
