---
name: concurrency-and-race-condition-diagnosis
description: "Use when diagnosing or preventing race conditions, deadlocks, lost updates, and thread-safety bugs in application code, jobs, and database transactions. Use para diagnosticar e prevenir condições de corrida, deadlocks, atualizações perdidas e falhas de thread safety em código, jobs e transações de banco."
---

# Concurrency and race conditions

This skill covers **defects caused by execution order or overlap**. See `../systematic-bug-diagnosis/SKILL.md` for general diagnosis, `../idempotency-and-reconciliation/SKILL.md` for duplicate effects on redelivery, `../flaky-test-diagnosis-and-remediation/SKILL.md` for flaky tests, and `../database-performance-optimization/SKILL.md` for slow database workloads.

To distribute CPU-intensive computations across local workers, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Part 1 — Reading and diagnosis

1. Describe the symptom and when it occurs, such as wrong results under load, lost updates, duplicates, hangs, intermittent failures, or slower execution with more threads. Record the runtime, concurrency model, and database or cache.
2. Locate **shared state** in globals, singletons, in-memory caches, files, database rows and counters, queues, and external resources. Flag non-atomic read-decide-write operations.
3. Classify likely patterns, including check-then-act races, lost updates, dirty or nonrepeatable reads, inconsistent lock ordering, starvation, lock leaks, unsafe object publication, and non-thread-safe structures.
4. Reproduce deterministically where practical. Increase concurrency, add test synchronization points or delays, and use runtime race detectors, thread sanitizers, or database deadlock logs in a test environment. Record conditions that could not be reproduced.

In **read-only mode**, deliver the shared-state inventory and findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` without modifying code.

## Part 2 — Implementation and validation

1. Write a test that forces the relevant overlap and verify that it fails for the expected reason before the fix.
2. Choose the smallest suitable mechanism. Consider atomic increments or conditional database updates, uniqueness constraints, optimistic locking with a version column, `SELECT ... FOR UPDATE`, advisory locks, suitable isolation, queues serialized by key, or immutable structures. Eliminate unnecessary shared state where possible.
3. Prevent deadlocks with consistent global lock ordering, narrow critical sections, timeouts, detection, and safe retry. Release locks before network calls and across transaction boundaries.
4. Check for added contention by measuring latency and throughput before and after under representative load using `../load-and-capacity-testing/SKILL.md`.
5. Repeat the concurrency test across workloads and keep it in the regression suite. Record the cause, chosen mechanism, trade-offs, and unverified conditions.

## Deliverables

Deliver the shared-state and cause report, regression test, fix, before-and-after measurements, and remaining coverage gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If simultaneous orders cause incorrect inventory, test parallel requests, replace read-then-write with an atomic conditional update, and verify the final count over hundreds of runs.

In a partial installation, apply the equivalent minimum checks and record any pending work.
