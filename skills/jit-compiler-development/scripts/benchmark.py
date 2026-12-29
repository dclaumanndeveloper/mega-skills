"""Compare public entry points, including verification in vm.run."""
from statistics import median
from timeit import repeat, timeit
from jit import Runtime, vm


def measure(call):
    return median(repeat(call, repeat=5, number=500)) * 1e6 / 500


for size in (1, 64):
    blob = vm.encode([("PUSH", 1)] + [("PUSH", 2), ("ADD", 0)] * size + [("RET", 0)])
    rt = Runtime(threshold=1)
    cold = timeit(lambda: rt.run(blob), number=1) * 1e6
    if rt.mode != "jit" or rt.run(blob) != vm.run(blob):
        raise RuntimeError("JIT unavailable or result mismatch")
    baseline = measure(lambda: vm.run(blob))
    warm = measure(lambda: rt.run(blob))
    print(f"{size} additions, us/call: compile+first={cold:.2f}, "
          f"verify+interpret={baseline:.2f}, cached={warm:.2f}, ratio={baseline/warm:.2f}x")
