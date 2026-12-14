---
name: service-resilience-testing
description: "Use when planning, implementing, or running controlled service resilience tests in authorized environments and verifying recovery after dependency failures (e.g. what happens when a dependency goes down, broker or database outage, timeouts, retries and circuit breakers). Use também para planejar e executar testes controlados de resiliência e recuperação a falhas (p. ex.: o que acontece se uma dependência cair, queda de fila ou banco, timeouts, retentativas e circuit breaker)."
---

# Service resilience and failure testing

Verify how an application degrades and recovers when a dependency slows down or becomes unavailable. Use reproducible tests, test data, and controlled fault mechanisms.

## 1. Plan

- Identify the revision, environment, critical flows, dependencies, and owners. For each scenario, define the fault, scope, maximum duration, load, expected behavior, evidence, stop criteria, and recovery procedure.
- Use an isolated environment by default. Confirm explicit authorization for the target, window, scope, and effect before testing shared or production environments. Protect credentials and data. Ensure the intervention can be stopped and reversed even if the executor fails.
- Measure a baseline with the same load and configuration. Define acceptable error rates, latency, recovery time, and loss for the flow. Include business invariants such as persistence of accepted orders and protection against duplicate effects.

## 2. Implement and run

| Controlled fault | What to verify |
| --- | --- |
| Slow or unavailable dependency | Timeouts, fallback, bounded retries, circuit breakers where used, and recovery. |
| Unavailable broker or consumer | Acknowledgments, durability, lag, resumption, and deduplication. |
| Instance restarts during processing | Persisted state, reconnection, resumption, and continuity. |

- For a game day, state a steady-state hypothesis such as “with one node down, error rates stay below 1%.” Begin with the smallest scope and grow it gradually. Assign a facilitator who can stop the exercise, notify affected teams, and record what on-call staff detected and how quickly, alongside system behavior. Reuse the project's test framework and infrastructure. Prefer simulated dependencies, test proxies, or controls in the isolated environment. Version configuration and parameters. Run a short rehearsal to confirm the target and rollback.
- Apply one fault at a time so effects can be attributed. Record times before, during, and after the test. Observe the workflow through normal entry points and correlate metrics, logs, and traces with [microservices-observability](../microservices-observability/SKILL.md). Stop when a limit is reached, telemetry is lost, or an effect goes out of scope.
- Remove the fault even if the test is interrupted. Confirm configuration restoration, traffic recovery, queue drainage, and data invariants. If the service remains degraded, use [incident-response](../incident-response/SKILL.md) within the authorized scope.

## 3. Deliver and revalidate

- Deliver the plan, scripts or tests, run commands, and report. Include environment, revision, load, duration, impact, recovery time, data integrity, evidence, prioritized fixes, and outstanding steps. Identify which scenarios were prepared, simulated, or executed.
- After an authorized fix, repeat the scenario under the same conditions and compare outcomes. Use [automated-regression-testing](../automated-regression-testing/SKILL.md) for deterministic checks in isolated environments. In a partial installation, use equivalent minimum checks for unavailable related skills and record what is pending or out of scope.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In isolated staging, briefly stop the test broker. Verify that accepted orders were persisted and the API met its timeout. Restore the broker, watch the queue drain, and confirm redeliveries did not duplicate effects.

## Related skills

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) for disaster recovery exercises.

In a partial installation, apply the equivalent minimum checks and record any pending work.
