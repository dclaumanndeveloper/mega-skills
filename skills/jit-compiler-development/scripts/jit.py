"""Single-threaded adaptive MSV1 runtime. Only generated Wasm reaches Cranelift."""
from collections import OrderedDict
from pathlib import Path
import sys

import wasmtime as wasm

VM = Path(__file__).resolve().parents[2] / "virtual-machine-and-bytecode-development" / "scripts"
if not (VM / "vm.py").is_file():
    sys.exit("Install virtual-machine-and-bytecode-development alongside this skill.")
sys.path.insert(0, str(VM))
import vm


def lower(code):
    """Check each intermediate exactly before specializing to signed i64."""
    stack, instructions = [], []
    for pc, (op, arg) in enumerate(code):
        if op == "RET":
            if pc != len(code) - 1:
                return None
            break
        if op == "PUSH":
            stack.append(arg)
            # Keep the first operand dynamic so the backend cannot fold the entire program.
            instructions.append("local.get 0" if pc == 0 else f"i64.const {arg}")
        elif op == "NEG":
            stack[-1] = -stack[-1]
            instructions.extend(["i64.const -1", "i64.mul"])
        elif op in vm.MATH:
            right = stack.pop()
            stack[-1] = vm.MATH[op](stack[-1], right)
            instructions.append("i64." + op.lower())
        else:
            return None
        if not -(1 << 63) <= stack[-1] < (1 << 63):
            return None
    return '(module (func (export "run") (param i64) (result i64) ' + " ".join(instructions) + '))'


class Runtime:
    def __init__(self, threshold=3, capacity=16):
        if threshold < 1 or capacity < 1:
            raise ValueError("positive threshold and capacity required")
        self.threshold, self.capacity = threshold, capacity
        self.entries = OrderedDict()
        self.engine = None
        self.compilations = 0
        self.mode = "cold"

    def build(self, code):
        wat = lower(code)
        if wat is None:
            return None
        if self.engine is None:
            config = wasm.Config()
            config.strategy = "cranelift"
            config.cranelift_opt_level = "speed"
            config.parallel_compilation = False
            self.engine = wasm.Engine(config)
        module = wasm.Module(self.engine, wat)
        store = wasm.Store(self.engine)
        instance = wasm.Instance(store, module, [])
        self.compilations += 1
        return store, instance.exports(store)["run"], code[0][1]

    def run(self, blob):
        if type(blob) is not bytes or not 14 <= len(blob) <= 10244:
            raise ValueError("bad bytecode input")
        if blob not in self.entries:
            code = vm.verify(blob)
            if len(self.entries) >= self.capacity:
                self.entries.popitem(last=False)
            self.entries[blob] = [0, code, None]
        self.entries.move_to_end(blob)
        entry = self.entries[blob]
        if entry[0] < self.threshold:
            entry[0] += 1
            if entry[0] < self.threshold:
                self.mode = "cold"
                return vm.run(blob)
            try:
                entry[2] = self.build(entry[1])
            except wasm.WasmtimeError:
                entry[2] = None
        if entry[2] is not None:
            store, function, first = entry[2]
            try:
                result = function(store, first)
                self.mode = "jit"
                return result
            except (wasm.Trap, wasm.WasmtimeError):
                # Eligible blocks are pure, so restarting at instruction zero is safe.
                entry[2] = None
        self.mode = "fallback"
        return vm.run(blob)
