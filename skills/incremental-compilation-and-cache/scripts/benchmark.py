from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter
from incremental import build

sources = {f"m{i}": "+".join(["1"] * 40) for i in range(64)}
sources["total"] = "+".join(sources)
samples = []
for _ in range(7):
    with TemporaryDirectory() as tmp:
        cache = Path(tmp)
        build(sources, cache)
        edited = dict(sources, m0="41")
        start = perf_counter()
        result, rebuilt = build(edited, cache)
        middle = perf_counter()
        reference, _ = build(edited, cache, clean=True)
        end = perf_counter()
        if result != reference or rebuilt != ["m0", "total"]:
            raise RuntimeError("unexpected artifacts or rebuild set")
        samples.append(((middle-start)*1000, (end-middle)*1000))
incremental, clean = map(median, zip(*samples))
print(f"2/65 rebuilt, median ms: incremental={incremental:.2f}, clean={clean:.2f}")
