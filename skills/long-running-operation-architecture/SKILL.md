---
name: long-running-operation-architecture
description: "Use when designing long-running asynchronous operations with HTTP 202, status polling, progress, cancellation and checkpoint recovery, or planning workflow versioning and migration of in-flight runs. Use para projetar operações assíncronas de longa duração com acompanhamento de progresso, cancelamento e retomada por checkpoints ou planejar versionamento e migração de fluxos em execução."
---

# Long-running asynchronous operations

## Part 1 — Reading and diagnosis

1. Collect duration, connection limits, clients, stages, irreversible effects and result retention. Identify where users can disconnect and how they find the operation after signing in again.
2. Model transitions among pending, running, cancellation requested, cancelled, succeeded and failed. Define who may start, inspect, cancel and retrieve results per tenant. Record safe interruption points and partial completion criteria.
3. Compare polling, server-sent events and webhooks against client connectivity. Keep a durable status record to recover from missed notifications.
4. Before deployment, inventory runs by workflow version, stage and pending wait. Compare states, rules, checkpoint schemas, events, timers and compensations. Build a compatibility matrix by source version, target version and worker. Identify runs that can finish on their original version, migrate at a safe point or require intervention.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing systems or injecting faults.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Validate the request and persist the operation and enqueue intent in one transaction before returning HTTP 202 Accepted with an identifier and Location. Bind the idempotency key to the caller, tenant and payload. Return the existing operation for identical retries and reject changed payloads under the same key.
2. Authorize each lookup and return state, version, stage, committed units, last update and a protected result link or sanitized error. Show percentages only for known totals. Guide polling with Retry-After and document result expiry.
3. Save the input version and committed position at each checkpoint together with local effects. For external effects use stable per-stage identifiers and reconcile unknown outcomes before retrying. Resume from the last committed point without discarding partial failures.
4. Accept cancellation requests idempotently and check the version when changing state. The worker confirms termination at a safe point. If completion already won the race, preserve the result. Record irreversible effects and pending compensation.
5. Publish notifications after persisting terminal state. Deduplicate deliveries by event and allow status retrieval. In isolation simulate a lost initial response, mid-batch restart, concurrent completion and cancellation, missed notification and lookup by another tenant. Verify one terminal outcome and no duplicated effects.

### Workflow versioning and in-flight migration

1. Persist the workflow definition version at run creation separately from the revision used for concurrency control. Route tasks, signals and resumptions to compatible workers. Roll out the new version gradually for new runs and retain the previous one while work depends on it.
2. For history replay engines, preserve the recorded decision order. Use engine versioning mechanisms and recorded results for time, randomness and external calls. Replay sanitized histories in isolation without repeating real effects. Block deployment if a declared compatible combination diverges.
3. Rehearse migration on copies. Map states and transitions with [state machines](../domain-state-machine-design/SKILL.md) and preserve [saga compensations](../distributed-transactions-and-sagas/SKILL.md). At a safe point, prevent concurrent writes, reconcile uncertain effects and atomically commit the idempotent checkpoint transformation and new version. Preserve effect identifiers, deadlines and pending signals. Record source, target and outcome.
4. On regression, pause migrations and route new operations to the stable version. Retain a compatible worker for migrated states. Reverse data only with a validated inverse transformation that preserves subsequent effects. Otherwise fix forward.
5. Test mixed versions, interrupted and repeated migration, late events and rollback. For an order charged under version 1, verify that version 2 resumes at the correct step without another charge. Deliver the matrix, evidence of preserved progress and old version retirement criteria.

Deliver the API contract, state diagram, implementation, tests and rollback plan preserving status queries and in-flight operations.

### Example

For a long-running import, return HTTP 202, poll for progress and restart the worker after the third checkpoint. Verify recovery without duplicate rows and test cancellation during the next batch.

## Related skills

- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for queues and workers.
- [rest-api-design](../rest-api-design/SKILL.md) for HTTP conventions.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for uncertain effects.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
