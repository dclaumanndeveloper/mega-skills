---
name: load-and-capacity-testing
description: Use when creating load tests, measuring service capacity, diagnosing bottlenecks under load, or adding performance regression checks to CI. Use também para criar testes de carga, medir capacidade, diagnosticar gargalos sob pressão e validar desempenho no CI.
---

# Load and capacity testing

Build reproducible tests for authorized services. Use short CI scenarios to catch regressions and representative workloads to measure capacity.

**Execution mode.** For reviews and audits, work in read-only mode and deliver findings and a prioritized plan. Change files, CI, deployments, or environments only when the request explicitly authorizes implementation.

## 1. Define environment, load, and criteria

- Identify the stack, existing tools, and entry points. Reuse k6, Locust, JMeter, or the project's tool. Confirm the target, dependencies, test data, and authorized throughput, concurrency, and duration limits.
- Use an isolated environment by default. Confirm authorization for the target, window, and load before testing shared or production environments. Use test operations with controlled effects, isolate external consumers where possible, and protect secrets and data.
- Define traffic profile, operation mix, authentication, data volume, warmup, and cache state. Use an arrival rate for offered traffic or concurrency for simultaneous sessions. Record p95, p99, completed throughput, and errors by operation, with success and stop criteria. Include sample size when interpreting percentiles.

## 2. Implement and run

| Scenario | Purpose |
| --- | --- |
| Smoke | Check the script and expected responses with a few operations. |
| Normal load and ramp | Measure expected behavior and find the highest sustained load meeting the criteria. |
| Spike | Verify the effects of a rapid increase and recovery to normal. |
| Soak | Investigate queue buildup, degradation over time, and resource consumption. |

- Verify functional success. Distinguish timeouts, application errors, expected limits, and operations dropped by the load generator. Identify generator saturation before attributing limits to the service. Stop at authorized limits or safety conditions.
- Correlate results with CPU, memory, pools, databases, queues, and dependencies via [microservices observability](../microservices-observability/SKILL.md). Use [database optimization](../database-performance-optimization/SKILL.md) to investigate database bottlenecks where needed.
- Repeat relevant workloads under comparable conditions. Report observed capacity with the tested profile and environment. If the highest tested load passes, report an observed lower bound and what remains unmeasured.

## 3. Configure CI performance regression checks

- Version a short scenario with warmup, controlled data, and bounded load. Run it against a reproducible test environment. Compare against project thresholds or a runner-compatible baseline. Verify sample size and variability before requiring a percentile check.
- Fail the check when a confirmed regression exceeds required criteria. Report infrastructure failures and insufficient samples separately. Retain the first result when retrying, and test passing and failing cases before linking the check to [release review](../release-readiness-review/SKILL.md).
- Run extensive scenarios on demand or on an authorized schedule. Restrict jobs to test credentials and destinations and retain sanitized reports.

## 4. Deliver

Include scripts, commands, CI configuration, and a report covering revision, data, environment, offered and completed load, latency, errors, and observed capacity. Report findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Record what ran and what still depends on access or infrastructure. In a partial installation, use equivalent minimum checks for unavailable related skills and record what is pending or out of scope.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an API accepts requests quickly while queue delay grows, measure time to completion. Report the load at which the full service meets its criteria. In CI, run a short scenario and verify that a completion-time regression fails the check.

In a partial installation, apply the equivalent minimum checks and record any pending work.
