"""Bounded path specialization for closed MSV1 programs with no external effects."""
from dataclasses import dataclass
from pathlib import Path
import sys

VM = Path(__file__).resolve().parents[2] / "virtual-machine-and-bytecode-development" / "scripts"
if not (VM / "vm.py").is_file():
    sys.exit("Install virtual-machine-and-bytecode-development alongside this skill.")
sys.path.insert(0, str(VM))
import vm


@dataclass(frozen=True)
class Definition:
    pc: int
    op: str
    inputs: tuple
    value: int


@dataclass(frozen=True)
class Result:
    blob: bytes
    definitions: tuple
    path: tuple
    reason: str


def successors(code):
    """Instruction CFG. CALL has callee and continuation edges, RET uses the frame."""
    edges = []
    for pc, (op, arg) in enumerate(code):
        if op == "RET":
            edges.append(())
        elif op == "JMP":
            edges.append((arg,))
        elif op in ("JZ", "CALL"):
            edges.append((arg, pc + 1))
        else:
            edges.append((pc + 1,))
    return edges


def optimize(blob):
    code = vm.verify(blob)
    edges = successors(code)
    definitions, path, numbers = [], [], {}
    pc, frames, stack = 0, [], []

    def result(reason, output=blob):
        return Result(output, tuple(definitions), tuple(path), reason)

    # At most one allocation per step. Stay within the VM's 128 heap slots,
    # below its execution budget, even when replaying a loop or inlining calls.
    for _ in range(128):
        path.append(pc)
        op, arg = code[pc]
        if op == "CALL":
            if len(frames) >= 32:
                return result("call limit")
            frames.append((edges[pc][1], stack))
            pc, stack = edges[pc][0], []
            continue
        if op == "RET":
            ref = stack.pop()
            if frames:
                pc, stack = frames.pop()
                stack.append(ref)
                continue
            value = definitions[ref].value
            if value.bit_length() > 64:
                return result("wide result")
            # All values on this path are known. Only the returned constant is live.
            output = vm.encode([("PUSH", value), ("RET", 0)])
            vm.verify(output)
            if len(output) >= len(blob):
                return result("no reduction")
            return result("folded", output)
        if op == "JZ":
            pc = edges[pc][int(definitions[stack.pop()].value != 0)]
            continue
        if op == "JMP":
            pc = edges[pc][0]
            continue
        if op not in vm.MATH and op not in ("NEG", "PUSH"):
            return result("unsupported")
        arity = 2 if op in vm.MATH else int(op == "NEG")
        inputs = tuple(stack[-arity:]) if arity else ()
        if arity:
            del stack[-arity:]
        key = op, arg, inputs
        if key not in numbers:
            values = [definitions[i].value for i in inputs]
            if op == "PUSH":
                value = arg
            elif op == "NEG":
                value = -values[0]
            else:
                value = vm.MATH[op](*values)
            if value.bit_length() > 256:
                return result("integer limit")
            numbers[key] = len(definitions)
            definitions.append(Definition(pc, op, inputs, value))
        stack.append(numbers[key])
        pc = edges[pc][0]
    return result("analysis budget")


if __name__ == "__main__":
    original = vm.compile_source("(x + 2) * (x + 2)", {"x": 5})
    optimized = optimize(original)
    print(vm.disassemble(original), "=>", vm.disassemble(optimized.blob), sep="\n")
    print(optimized.reason, vm.run(optimized.blob))
