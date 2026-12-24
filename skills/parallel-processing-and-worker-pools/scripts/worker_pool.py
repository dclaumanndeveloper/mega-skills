"""Bounded submission for trusted, finite CPU jobs. Results are kept in memory."""
from concurrent.futures import CancelledError, FIRST_COMPLETED, ProcessPoolExecutor, wait
from math import isfinite
from multiprocessing import get_context
from statistics import median
from time import monotonic


def run_batch(fn, items, *, workers, timeout=None, cancel=None):
    """Stop scheduling on failure, cancellation or deadline, then drain running jobs.

    timeout is a batch budget in seconds, not a hard kill. The input iterator
    must not block. Functions and values must be picklable. No automatic retry.
    """
    if type(workers) is not int or workers < 1:
        raise ValueError("workers must be a positive integer")
    if timeout is not None and (not isfinite(timeout) or timeout < 0):
        raise ValueError("invalid timeout")
    deadline = None if timeout is None else monotonic() + timeout

    def check():
        if cancel is not None and cancel.is_set():
            raise CancelledError()
        if deadline is not None and monotonic() >= deadline:
            raise TimeoutError("batch deadline reached")

    check()
    source = iter(items)
    pending, results = {}, []
    exhausted = False
    with ProcessPoolExecutor(max_workers=workers, mp_context=get_context("spawn")) as pool:
        try:
            while pending or not exhausted:
                check()
                while not exhausted and len(pending) < workers * 2:
                    try:
                        item = next(source)
                    except StopIteration:
                        exhausted = True
                        break
                    check()
                    pending[pool.submit(fn, item)] = len(results)
                    results.append(None)
                if pending:
                    done, _ = wait(pending, timeout=0.05, return_when=FIRST_COMPLETED)
                    for future in done:
                        results[pending.pop(future)] = future.result()
            check()
        finally:
            for future in pending:
                future.cancel()
    return results


def workload(size):
    return sum((i * 17) % 101 for i in range(size))


if __name__ == "__main__":
    data = [600000 + i * 10000 for i in range(16)]
    timings = {"serial": [], "pool": []}
    for trial in range(5):
        outputs = {}
        for mode in (("serial", "pool") if trial % 2 == 0 else ("pool", "serial")):
            start = monotonic()
            outputs[mode] = (list(map(workload, data)) if mode == "serial"
                             else run_batch(workload, data, workers=2))
            timings[mode].append(monotonic() - start)
        if outputs["serial"] != outputs["pool"]:
            raise RuntimeError("result mismatch")
    serial, parallel = map(median, (timings["serial"], timings["pool"]))
    print(f"5 runs, 16 tasks, 2 workers, cold median: serial={serial:.4f}s "
          f"pool={parallel:.4f}s speedup={serial/parallel:.2f}x")
