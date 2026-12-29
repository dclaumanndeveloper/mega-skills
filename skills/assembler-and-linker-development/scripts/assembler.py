"""Two-pass assembler and static linker for the sibling MSV1 VM."""
import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys

VM = Path(__file__).resolve().parents[2] / "virtual-machine-and-bytecode-development" / "scripts"
if not (VM / "vm.py").is_file():
    sys.exit("Install virtual-machine-and-bytecode-development alongside this skill.")
sys.path.insert(0, str(VM))
import vm

NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9]{0,63}")


@dataclass
class Module:
    code: list = field(default_factory=list)
    labels: dict = field(default_factory=dict)
    imports: dict = field(default_factory=dict)
    exports: dict = field(default_factory=dict)


def assemble(filename, source):
    module = Module()
    for line, raw in enumerate(source.splitlines(), 1):
        at = f"{filename}:{line}"
        tokens = raw.partition(";")[0].split()
        if not tokens:
            continue
        op, *args = tokens
        if op.endswith(":"):
            name = op[:-1]
            if args or not NAME.fullmatch(name) or name in module.labels or name in module.imports:
                raise ValueError(f"{at}: invalid or duplicate label {name}")
            module.labels[name] = (len(module.code), at)
            continue
        if op in (".import", ".export"):
            if len(args) != 1 or not NAME.fullmatch(args[0]):
                raise ValueError(f"{at}: expected symbol")
            name = args[0]
            if name in module.imports or name in module.exports or (op == ".import" and name in module.labels):
                raise ValueError(f"{at}: conflicting declaration {name}")
            table = module.imports if op == ".import" else module.exports
            table[name] = at
            continue
        if op not in vm.OPS or len(args) != int(op in vm.TARGETS or op == "PUSH"):
            raise ValueError(f"{at}: invalid instruction or arity {op}")
        operand = 0
        if op == "PUSH":
            if not re.fullmatch(r"-?[0-9]{1,20}", args[0]) or int(args[0]).bit_length() > 64:
                raise ValueError(f"{at}: invalid integer")
            operand = int(args[0])
        elif op in vm.TARGETS:
            operand = args[0]
            if not NAME.fullmatch(operand):
                raise ValueError(f"{at}: expected target name")
        if len(module.code) >= 1024:
            raise ValueError(f"{at}: instruction limit")
        module.code.append((op, operand, at))
    for name, (index, at) in module.labels.items():
        if index == len(module.code):
            raise ValueError(f"{at}: label has no instruction {name}")
    if not module.code:
        raise ValueError(f"{filename}:1: empty module")
    if module.code[-1][0] not in ("RET", "JMP"):
        raise ValueError(f"{module.code[-1][2]}: module fallthrough")
    return module


def link(modules):
    layout, exports = [], {}
    base = 0
    for module in modules:
        local = {key: base + index for key, (index, _) in module.labels.items()}
        layout.append((module, local))
        for name, at in module.exports.items():
            if name not in local or name in exports:
                raise ValueError(f"{at}: missing or duplicate export {name}")
            exports[name] = local[name]
        base += len(module.code)
        if base > 1024:
            raise ValueError(f"{module.code[-1][2]}: linked program too large")
    rows, locations = [], []
    for module, symbols in layout:
        for name, at in module.imports.items():
            if name not in exports:
                raise ValueError(f"{at}: unresolved import {name}")
            symbols[name] = exports[name]
        for op, arg, at in module.code:
            if op in vm.TARGETS:
                if arg not in symbols:
                    raise ValueError(f"{at}: unknown target {arg}")
                arg = symbols[arg]
            rows.append((op, arg))
            locations.append(at)
    blob = vm.encode(rows)
    try:
        vm.verify(blob)
    except vm.VerificationError as exc:
        raise ValueError(f"{locations[exc.pc]}: {exc}") from exc
    return blob


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("sources", nargs="+", type=Path)
    parser.add_argument("-o", type=Path, help="new MSV1 output file")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    try:
        blob = link(assemble(path, path.read_text(encoding="utf8")) for path in args.sources)
        if args.o:
            with args.o.open("xb") as output:
                output.write(blob)
        if args.run:
            print(vm.run(blob))
        elif not args.o:
            print(vm.disassemble(blob))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
