"""MSV1: 4-byte header, then opcode + signed 9-byte big-endian operand."""
import operator
from pathlib import Path
import sys

HEADER = b"MSV1"
OPS = ("PUSH", "NEG", "ADD", "SUB", "MUL", "JZ", "JMP", "CALL", "RET")
TARGETS = {"JZ", "JMP", "CALL"}
MATH = {"ADD": operator.add, "SUB": operator.sub, "MUL": operator.mul}


def encode(rows):
    out = bytearray(HEADER)
    for op, arg in rows:
        if len(out) >= 4 + 1024 * 10 or type(arg) is not int or arg.bit_length() > 64:
            raise ValueError("operand or program limit")
        out.append(OPS.index(op))
        out.extend(arg.to_bytes(9, "big", signed=True))
    return bytes(out)


def compile_source(source, bindings):
    path = Path(__file__).resolve().parents[2] / "compiler-and-transpiler-development" / "scripts"
    if not (path / "compiler.py").is_file():
        raise RuntimeError("install compiler-and-transpiler-development alongside this skill")
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
    from compiler import compile_expression
    rows = []
    for ins in compile_expression(source, bindings.keys()):
        if ins.opcode == "LOAD":
            rows.append(("PUSH", bindings[ins.operand]))
        else:
            rows.append((ins.opcode, ins.operand if ins.opcode == "PUSH" else 0))
    return encode(rows + [("RET", 0)])


class VerificationError(ValueError):
    def __init__(self, pc, message):
        self.pc = pc
        super().__init__(message)


def verify(blob):
    if (type(blob) is not bytes or not blob.startswith(HEADER)
            or not 14 <= len(blob) <= 10244 or (len(blob) - 4) % 10):
        raise ValueError("bad header or size")
    code = []
    for i in range(4, len(blob), 10):
        if blob[i] >= len(OPS):
            raise ValueError("unknown opcode")
        op = OPS[blob[i]]
        arg = int.from_bytes(blob[i+1:i+10], "big", signed=True)
        if arg.bit_length() > 64 or (op not in TARGETS and op != "PUSH" and arg):
            raise ValueError("invalid operand")
        code.append((op, arg))

    # Each function starts with an empty stack and returns a single integer.
    work = [(0, 0)]
    heights = {}
    while work:
        pc, depth = work.pop()
        if not 0 <= pc < len(code):
            raise ValueError("invalid target or fallthrough")
        if pc in heights:
            if heights[pc] != depth:
                raise VerificationError(pc, "inconsistent stack depth")
            continue
        heights[pc] = depth
        op, arg = code[pc]
        if op == "RET":
            if depth != 1:
                raise VerificationError(pc, "return requires one value")
            continue
        needed = 2 if op in MATH else int(op in ("NEG", "JZ"))
        if depth < needed:
            raise VerificationError(pc, "stack underflow")
        depth += int(op in ("PUSH", "CALL")) - int(op in MATH or op == "JZ")
        if depth > 64:
            raise VerificationError(pc, "stack limit")
        if op in TARGETS:
            work.append((arg, 0 if op == "CALL" else depth))
        if op != "JMP":
            work.append((pc + 1, depth))
    if len(heights) != len(code):
        missing = next(i for i in range(len(code)) if i not in heights)
        raise VerificationError(missing, "unreachable instructions")
    return code


def disassemble(blob):
    return "\n".join(f"{pc:04} {op} {arg}" for pc, (op, arg) in enumerate(verify(blob)))


def run(blob, trace=None):
    code = verify(blob)
    pc, frames, stack, heap = 0, [], [], {}

    def push(value):
        if value.bit_length() > 256:
            raise ValueError("integer limit")
        if len(heap) >= 128:
            # Boxed integers have no outgoing edges. Mark all active frame roots.
            live = set(stack)
            for _, saved in frames:
                live.update(saved)
            for ref in heap.keys() - live:
                del heap[ref]
            if len(heap) >= 128:
                raise ValueError("heap limit")
        ref = next(i for i in range(128) if i not in heap)
        heap[ref] = value
        stack.append(ref)

    for _ in range(10000):
        op, arg = code[pc]
        if trace is not None:
            trace.append((pc, op, len(stack), len(frames)))
        pc += 1
        if op == "PUSH":
            push(arg)
        elif op == "NEG":
            push(-heap[stack.pop()])
        elif op in MATH:
            right, left = heap[stack.pop()], heap[stack.pop()]
            push(MATH[op](left, right))
        elif op == "CALL":
            if len(frames) >= 32:
                raise ValueError("call limit")
            frames.append((pc, stack))
            pc, stack = arg, []
        elif op == "RET":
            result = stack.pop()
            if not frames:
                return heap[result]
            pc, stack = frames.pop()
            stack.append(result)
        elif op == "JMP" or (op == "JZ" and heap[stack.pop()] == 0):
            pc = arg
    raise ValueError("instruction limit")


if __name__ == "__main__":
    program = compile_source("2 + 3 * x", {"x": 4})
    print(disassemble(program))
    print(run(program))
