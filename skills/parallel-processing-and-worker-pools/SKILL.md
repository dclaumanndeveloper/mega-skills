---
name: parallel-processing-and-worker-pools
description: "Use when parallelizing CPU-bound workloads with bounded local worker pools, sizing batches and benchmarking against serial execution. Use para implementar processamento paralelo local com pools de threads ou processos, limitar memória e comparar desempenho com a execução sequencial."
---

# Parallel processing and worker pools

## Part 1 — Analysis and planning

1. Detect language, runtime, OS, container, replicas and internal library parallelism. Profile the serial path with representative inputs. Separate CPU cost, I/O waits, allocations, copies and serialization. For durable queues and schedules, use scheduled-jobs-and-background-processing.
2. Identify independent units, shared data, output order, external effects and result reduction. Define exact equivalence or justified numerical tolerances and record memory and latency limits.
3. Estimate CPU capacity from affinity and effective quotas. Subtract parent, queues, results and safety margin from the memory budget. Divide the remainder by measured peak memory per worker. Use the smaller of the CPU and memory limits, account for nested pools and keep the serial path when capacity is insufficient.
4. Compare batch sizes and transfer costs. Plan in-flight task and byte limits, cancellation, deadlines, recovery and shutdown. Define acceptance criteria before benchmarking.

In **read-only mode**, preserve code and configuration and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Implement in the detected stack. Reuse Node.js Worker Threads. In browsers, use Web Workers and transfer buffers when ownership can move. In Python, use multiprocessing or ProcessPoolExecutor with picklable functions and a guarded `__main__` entry point.
2. In Go, bound goroutines with channels and context. In Rust, size a Rayon pool. In Java, configure ThreadPoolExecutor with a bounded queue and explicit saturation policy. Avoid multiplying threads per request.
3. Assign IDs and dispatch batches as slots become available. Apply producer backpressure, preserve order where required and stream large results to an incremental sink. Avoid concurrent writes to shared state.
4. Propagate deadlines and cancellation. Stop admission, cancel pending jobs and use cooperative checkpoints. Isolate hard deadlines in supervised processes. Handle broken pools, bound retries to idempotent operations and release resources even on failure.
5. Monitor utilization, queue depth, wait time, p95 duration, throughput, CPU, total memory, errors and cancellations. Test saturation, empty input, uneven tasks, order, exceptions, deadlines, recovery and shutdown without orphan workers.
6. Compare identical inputs in alternating repeated serial and parallel runs. Separate startup from warm operation. Check results before calculating speedup as serial time divided by parallel time. On regression or excess memory, tune batches and concurrency or revert to serial execution.

## Executable reference

From the skill folder run `python3 -B scripts/test_worker_pool.py` and `python3 -B scripts/worker_pool.py` when available. The example uses 16 synthetic tasks, two processes and five cold runs. It bounds submissions to two per worker and retains results in memory. The deadline stops admission and waits for started jobs. Avoid this example for tasks that can hang indefinitely.

## Delivery

Deliver code, tests, configuration, comparative metrics, limits and rollback plan. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, apply the same criteria and render Markdown to PDF with summary, evidence, severity, actions and limits. Report failures and pending tests.

### Example

When resizing images, compare small and large files. If transfer costs exceed thumbnail processing time, keep that group serial and process larger images in bounded batches.

## Related skills

- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md)
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
