---
name: idempotency-and-reconciliation
description: "Use when preventing duplicate effects or reconciling uncertain outcomes in HTTP APIs, webhooks, queues, and workers (e.g. charged twice after a retry, duplicate webhook or message, safe to retry, uncertain outcome after timeout). Use também para revisar ou implementar idempotência, deduplicação e reconciliação em APIs, webhooks e filas (p. ex.: cobrança duplicada após retentativa, webhook ou mensagem duplicada, seguro para repetir, resultado incerto após timeout)."
---

# Idempotency and reconciliation of operations

Identify the effects that must happen only once per business intent. Preserve that requirement under concurrency, retries, partial failures and redelivery.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## Diagnose and define the contract

- Map the operation, the producers, the consumers, the persisted effects and the transactional boundaries. Identify where a timeout, restart or failed acknowledgment leaves the outcome uncertain.
- Define the operation's stable identity, the scope per client and operation, the fields that characterize the intent and the retention period. Consider the retry window, reprocessing and the provider's retention. Keep identifiers and sensitive data out of logs.
- Define responses for a new intent, a completed repeat, a content conflict, processing in progress and an indeterminate outcome. Verify authorization before returning an already persisted result.

## Implement

- In HTTP, tie the key to the authorized identity, the operation and a stable representation of the relevant data. Use uniqueness or an atomic update to reserve the operation under concurrency. Reuse the completed result and reject the same key with a divergent intent.
- In webhooks, validate origin and integrity according to the contract. Use an event identity scoped to the sender and the account. Persist the receipt or the effect before acknowledging, according to the delivery contract. Apply ordering rules when late events could overwrite recent state.
- In queues, preserve the identifier on republication. Acknowledge the message after persisting the result. When the effect and the deduplication are in the same database, write them in the same transaction. Use an outbox when the write must publish an event and consult [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) when applicable.
- For external effects, propagate the key when the provider offers idempotency. On a timeout, query the state by the operation's identifier before repeating. If the outcome remains indeterminate, route it to reconciliation. Ensure that a stale reservation can be taken over without allowing two active executors or repeating an effect that is still uncertain.

## Test and deliver

- Use an authorized environment with test data and sandboxes. Test sequential and concurrent duplicates, reuse of the key with different data, out-of-order delivery when relevant and a crash after persisting the effect but before the ACK or the response. Test a timeout before and after the provider records the operation.
- Verify the number of effects, the final state, the response to repeats and the behavior when the key expires. Record the procedure to reconcile or route pending operations.
- Deliver the diagnosis, implementation, tests and evidence, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. State the scope of the guarantees, the external dependencies and the pending checks. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a payment returns a timeout, keep the outcome open and query the provider by the original identifier. If the charge is already confirmed, record the confirmation locally. Resend only when the contract and the verified state allow it, keeping the operation's identity.

## Related skills

- [control-plane-reconciliation](../control-plane-reconciliation/SKILL.md) to reconcile desired and observed state in control planes.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) for an applied case: asynchronous Pix and boleto confirmation and reconciliation.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
