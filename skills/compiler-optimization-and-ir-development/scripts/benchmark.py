"""Measure the public VM entry point, including verification on each run."""
from statistics import median
from timeit import repeat
from optimizer import optimize, vm


def micros(call):
    return median(repeat(call, number=500, repeat=5)) * 1e6 / 500


for source in ("x", "(x+2)*(x+2)", "+".join(["x"] * 32)):
    before = vm.compile_source(source, {"x": 5})
    after = optimize(before).blob
    if vm.run(before) != vm.run(after):
        raise RuntimeError("result mismatch")
    print(f"instructions {len(vm.verify(before))} -> {len(vm.verify(after))}, "
          f"optimize {micros(lambda: optimize(before)):.2f} us, "
          f"run {micros(lambda: vm.run(before)):.2f} -> {micros(lambda: vm.run(after)):.2f} us")
