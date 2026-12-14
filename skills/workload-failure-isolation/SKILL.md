---
name: workload-failure-isolation
description: "Use when workloads contend for shared resources and a critical flow needs isolation from saturation or dependency failures. Use ao projetar bulkheads entre cargas de trabalho."
---

# Workload failure isolation

## Part 1 — Review and diagnosis

1. Identify critical user journeys and workloads competing with them. Trace queues, executors, connection pools, and shared dependency resources. Include per-replica and global limits such as CPU, I/O, connections, locks, and provider quotas.
2. Measure each journey's baseline under normal and peak conditions. Define minimum throughput, latency, and error targets for the protected journey. Identify where waits and failures propagate and which resources need reserved capacity, caps, or physical isolation.
3. Define how to identify each workload class and what happens when its capacity runs out. Consider deferral, rejection, or degradation consistent with the contract. Set a global cap within measured dependency capacity and criteria for reviewing reservations. In read-only mode, deliver the contention map and validation plan.

## Part 2 — Implementation and validation

1. Separate queues, executors, or pools at the identified contention point. Reserve capacity for the critical journey and cap other workloads. Validate the aggregate budget after scaling and during deployments with mixed versions. If a downstream dependency still shares CPU, I/O, or locks, enforce limits at that layer or use an isolated resource as needed.
2. Classify requests reliably at entry points and preserve classification in asynchronous tasks. Apply caps before acquiring scarce resources. Bound waits and retries and release resources on cancellation. When unused capacity can be borrowed, verify the reservation can be reclaimed in time. Reuse `rate-limiting-and-backpressure` for admission and flow policies.
3. Reproduce concurrent workloads in a test environment. For example, run checkout and exports against the same database. Saturate exports and verify checkout maintains its targets while export queries consume CPU, I/O, or locks. Test a slow dependency, full queue, replica scale-up, and backlog recovery. Use `service-resilience-testing` for controlled failure drills.
4. Record tail latency, success, rejection, queue wait, and resource usage by class. Verify the global cap and queue recovery time. Before expanding the change, define how to roll back routing and drain queues without losing or duplicating in-flight work.

Deliver the contention map, isolated resources, per-class and global budgets, test results, and rollback strategy.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To protect checkout from a reporting job, assign each workload a separate connection pool and queue. Cap reporting concurrency, allow deferral or rejection once the cap is reached, and load test to verify checkout latency holds.
