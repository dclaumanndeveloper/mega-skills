---
name: workload-failure-isolation
description: "Use when workloads contend for shared resources and a critical flow needs isolation from saturation or dependency failures, or when designing graceful degradation and read-only fallback. Use ao projetar bulkheads entre cargas de trabalho, degradação controlada e recuperação gradual após falhas parciais."
---

# Workload failure isolation

## Part 1 — Review and diagnosis

1. Identify critical user journeys and workloads competing with them. Trace queues, executors, connection pools, and shared dependency resources. Include per-replica and global limits such as CPU, I/O, connections, locks, and provider quotas.
2. Measure each journey's baseline under normal and peak conditions. Define minimum throughput, latency, and error targets for the protected journey. Identify where waits and failures propagate and which resources need reserved capacity, caps, or physical isolation.
3. Define how to identify each workload class and what happens when its capacity runs out. Consider deferral, rejection, or degradation consistent with the contract. Set a global cap within measured dependency capacity and criteria for reviewing reservations.
4. Build a matrix per journey covering essential and optional functions, dependencies, allowed operations in each mode and user notices. For each failure choose partial response, bounded stale reads, deferral or rejection. Record entry, exit and manual intervention criteria.

In **read-only mode**, deliver the contention map, matrix, validation plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing configuration or injecting faults.

## Part 2 — Implementation and validation

1. Separate queues, executors, or pools at the identified contention point. Reserve capacity for the critical journey and cap other workloads. Validate the aggregate budget after scaling and during deployments with mixed versions. If a downstream dependency still shares CPU, I/O, or locks, enforce limits at that layer or use an isolated resource as needed.
2. Classify requests reliably at entry points and preserve classification in asynchronous tasks. Apply caps before acquiring scarce resources. Bound waits and retries and release resources on cancellation. When unused capacity can be borrowed, verify the reservation can be reclaimed in time. Reuse [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) for admission and flow policies.
3. Reproduce concurrent workloads in a test environment. For example, run checkout and exports against the same database. Saturate exports and verify checkout maintains its targets while export queries consume CPU, I/O, or locks. Test a slow dependency, full queue, replica scale-up, and backlog recovery. Use [service-resilience-testing](../service-resilience-testing/SKILL.md) for controlled failure drills.
4. Record tail latency, success, rejection, queue wait, and resource usage by class. Verify the global cap and queue recovery time. Before expanding the change, define how to roll back routing and drain queues without losing or duplicating in-flight work.

### Graceful degradation and gradual recovery

1. Use per-dependency errors, latency and saturation to automate mode changes only for affected journeys. Set distinct entry and exit thresholds and windows based on measured targets. Require stability before restoring functions. Immediately block operations when integrity or authorization cannot be verified.
2. Use [emergency feature flags](../feature-flag-management/SKILL.md) to disable optional functions with an owner, expiry and change history. Define a safe default if the flag service fails. Manual overrides must never enable unsafe operations.
3. In read-only service mode, block affected mutations on the server, including asynchronous jobs. Preserve accepted work and reconcile uncertain effects before resuming. Follow [redundant APIs](../secure-redundant-apis/SKILL.md) for retry limits. For cached responses verify current authorization, tenant and maximum age. Show staleness and distinguish unavailable data from empty results.
4. Restore functions by cohort, bound queue draining and return to the previous mode if indicators worsen. Measure time per mode, affected users, essential journey completion and blocked operations. Deliver the matrix and transition history with test results.
5. In isolation interrupt recommendations and confirm checkout still works. If payment status is uncertain, keep the order pending without charging again. Simulate expired cache entries, unavailable flags and intermittent failures. Verify no forbidden writes, rapid mode switching or duplicate effects on recovery.

Deliver the contention map, isolated resources, per-class and global budgets, test results, and rollback strategy.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Test workload isolation and graceful degradation during saturation. Give reports and checkout separate queues and connection pools. Cap reporting concurrency, defer excess reports and verify critical checkout latency under load. Resume reports gradually after recovery.

In a partial installation, apply the equivalent minimum checks and record what is pending.
