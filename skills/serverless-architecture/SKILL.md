---
name: serverless-architecture
description: "Use when designing, reviewing, or migrating workloads to serverless functions and managed event triggers, including cold starts, timeouts, concurrency limits, and cost. Use para projetar, revisar e migrar cargas para funções serverless e gatilhos gerenciados: cold start, timeouts, limites de concorrência e custo."
---

# Serverless architecture

## Part 1 — Review and diagnosis

1. Identify the workload, platform (functions, on-demand containers, or managed orchestration), triggers (HTTP, queues, storage events, or schedules), expected latency, traffic volume, and variability. Check whether irregular traffic and short, independent executions favor serverless. Record when cost or latency favors an always-on service.
2. Map platform limits for runtime, memory, package size, account and function concurrency, connection quotas, and trigger-specific retry behavior. Identify local state, sessions, persistent database connections, and writes that assume a single execution.
3. Assess the lifecycle, including cold-start impact by route, initialization outside the handler, heavy dependencies, versions and aliases, environment variables, secrets, and per-function permissions. Look for broad permissions, synchronous chains of functions, and queues without dead-letter handling.

In **read-only mode**, deliver a matrix of `Function or trigger | Relevant limit | Risk | Proposed adjustment` and record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Design stateless functions with one responsibility and validated inputs. Store state in managed services. Make handlers idempotent for triggers with at-least-once delivery. Use `../idempotency-and-reconciliation/SKILL.md` for external effects and `../transactional-inbox/SKILL.md` for deduplication.
2. Control concurrency to protect dependencies. Set per-function caps, use a managed connection pool or database proxy, and buffer spikes with queues using `../rate-limiting-and-backpressure/SKILL.md`. Prefer events or managed orchestration with compensation over synchronous chains, following `../distributed-transactions-and-sagas/SKILL.md`.
3. Reduce cold starts with smaller packages, lazy initialization, and provisioned capacity where latency requires it. Measure the effect. Pin versions, publish with aliases, and preserve rollback to the previous version. Apply least privilege per function and store secrets in a manager, following `../cloud-iam-least-privilege/SKILL.md`.
4. Configure timeouts, retries with backoff, dead-letter queues, alarms, and correlated observability across triggers, functions, and dependencies, following `../microservices-observability/SKILL.md`. Model invocation, duration, and transfer costs and compare with an always-on design.
5. Test in isolation under representative load. Cover sudden spikes, duplicate deliveries, timeouts during processing, slow dependencies, and concurrency caps. Verify that effects are not duplicated, database connections stay within limits, and latency percentiles meet targets.

## Deliverables

Deliver the function-level design, limits and concurrency policy, retry and rollback strategy, cost model, and test evidence. Record triggers, platforms, and workloads still awaiting verification.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a function that processes uploads, make the handler idempotent by object key, cap concurrency to protect the database, configure a dead-letter queue, and test duplicate delivery of the same event.

In a partial installation, apply equivalent minimum checks and record pending items.
