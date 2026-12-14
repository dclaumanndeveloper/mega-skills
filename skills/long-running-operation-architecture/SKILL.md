---
name: long-running-operation-architecture
description: "Use when designing long-running asynchronous operations with HTTP 202, status polling, progress, cancellation and checkpoint recovery. Use para projetar operações assíncronas de longa duração com acompanhamento de progresso, cancelamento e retomada por checkpoints."
---

# Long-running asynchronous operations

## Part 1 — Reading and diagnosis

1. Collect duration, connection limits, clients, stages, irreversible effects and result retention. Identify where users can disconnect and how they find the operation after signing in again.
2. Model transitions among pending, running, cancellation requested, cancelled, succeeded and failed. Define who may start, inspect, cancel and retrieve results per tenant. Record safe interruption points and partial completion criteria.
3. Compare polling, server-sent events and webhooks against client connectivity. Keep a durable status record to recover from missed notifications.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing systems or injecting faults.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Validate the request and persist the operation and enqueue intent in one transaction before returning HTTP 202 Accepted with an identifier and Location. Bind the idempotency key to the caller, tenant and payload. Return the existing operation for identical retries and reject changed payloads under the same key.
2. Authorize each lookup and return state, version, stage, committed units, last update and a protected result link or sanitized error. Show percentages only for known totals. Guide polling with Retry-After and document result expiry.
3. Save the input version and committed position at each checkpoint together with local effects. For external effects use stable per-stage identifiers and reconcile unknown outcomes before retrying. Resume from the last committed point without discarding partial failures.
4. Accept cancellation requests idempotently and check the version when changing state. The worker confirms termination at a safe point. If completion already won the race, preserve the result. Record irreversible effects and pending compensation.
5. Publish notifications after persisting terminal state. Deduplicate deliveries by event and allow status retrieval. In isolation simulate a lost initial response, mid-batch restart, concurrent completion and cancellation, missed notification and lookup by another tenant. Verify one terminal outcome and no duplicated effects.

Deliver the API contract, state diagram, implementation, tests and rollback plan preserving status queries and in-flight operations.

### Example

For a long-running import, return HTTP 202, poll for progress and restart the worker after the third checkpoint. Verify recovery without duplicate rows and test cancellation during the next batch.

## Related skills

- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for queues and workers.
- [rest-api-design](../rest-api-design/SKILL.md) for HTTP conventions.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for uncertain effects.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
