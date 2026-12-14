---
name: application-profiling
description: "Use when diagnosing server-side application CPU, memory, allocation, lock, or I/O bottlenecks with profilers, flame graphs, and continuous profiling. Use para diagnosticar gargalos de CPU, memória, alocação, bloqueios e I/O de aplicações no servidor com profilers, flame graphs e profiling contínuo."
---

# Application profiling

This skill covers **code running on the server**. Database bottlenecks are in `../database-performance-optimization/SKILL.md`, browser ones in `../frontend-performance-optimization/SKILL.md`, the machine's in `../cross-platform-performance/SKILL.md` and load in `../load-and-capacity-testing/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Define the symptom and the measurable goal: a route's latency, CPU usage, memory growth, garbage-collection pauses or throughput. Gather the version, runtime, environment, load and the window in which it occurs, and whether the problem can be reproduced outside production.
2. Establish the baseline with existing metrics and traces, according to `../microservices-observability/SKILL.md`, to locate the service and the type of resource that is limited: CPU, memory, locking, I/O wait or an external dependency. Profile only after knowing which resource to investigate.
3. Choose the runtime's tool (for example, CPU samplers, allocation and heap profiles, lock profiles or eBPF) and assess the overhead cost. In production, prefer low-cost sampling and short windows, with authorization, and protect the data that profiles and memory dumps may contain.

In **read-only mode**, deliver the collection plan and the findings with evidence, in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the environment.

## Part 2 — Implementation and validation

1. Collect profiles under representative load, with the same repeatable scenario, and capture several profiles to separate noise from pattern. For memory, compare heaps at different moments to distinguish retained growth from a transient peak.
2. Read the results by cumulative cost, such as flame graphs and call trees, and identify hot functions, excessive allocations, serialization, expensive regular expressions, lock contention, exhausted pools and blocking calls in loops. Confirm the hypothesis with a targeted measurement before changing the code.
3. Change one thing at a time, the smallest change that addresses the measured cause, and repeat the collection under the same conditions. Compare latency by percentile, CPU, memory and garbage collection before and after, with the variation between runs, and discard improvements that are within the noise.
4. Protect the gain with performance regression tests or budgets in CI and, when it makes sense, low-cost continuous profiling and alerts, with restricted access to the profiles. Confirm with the existing tests that the fix did not change functional correctness.
5. Record the diagnosis: symptom, evidence, cause, change, measured result and residual risks. Do not leave profilers or dumps active beyond the authorized window and delete artifacts that contain sensitive data.

## Delivery

Deliver the baseline, the relevant profiles (without sensitive data), the confirmed cause, the changes, the before and after measurements and the regression control. Record the scenarios and environments not yet measured.

## Continuous profiling in production

1. Confirm runtime and platform support for the desired profile types and choose an existing compatible backend, such as Grafana Pyroscope. Set sampling, retention, access and a resource budget before rollout. Restrict profile access and keep user and request identifiers out of labels.
2. Enable collection on a canary. Verify symbol resolution and bounded labels for service, environment and version. Check profile delivery, then compare CPU, memory and tail latency with an uninstrumented cohort under comparable load. Disable or tune collection when it exceeds the agreed budget.
3. Compare profiles from equivalent workloads and sampling windows across releases. Distinguish missing samples from zero activity and document differences in request volume or composition. Monitor ingestion health and record evidence, measured overhead, retention, and the procedure for turning collection off.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a route with high latency under load, collect a CPU profile in staging, identify that serialization dominates the time, change the serialization strategy and confirm the drop in p95 in a new round with the same load.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
