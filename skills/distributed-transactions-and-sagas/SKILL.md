---
name: distributed-transactions-and-sagas
description: "Use when designing, reviewing, implementing, or testing sagas for multi-service business transactions and compensating actions (e.g. saga pattern, compensating actions, one step fails across services). Use também para desenhar, revisar, implementar ou testar sagas, transações distribuídas e ações de compensação (p. ex.: padrão saga, ações de compensação, falha em uma etapa entre serviços). Use for consistency across microservices without two-phase commit."
---

# Distributed transactions and compensation

Coordinate local transactions across services with their own storage. Define how each step advances, recovers or compensates its effects according to the business invariants.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Design and review

- Map the flow, state owners, transactional boundaries, external effects and success conditions. For each step, document input, output, deadline, recoverable failures, confirmed effects and permitted compensations. Record intermediate states visible to users.
- Reuse the project's architecture. In orchestration, persist the coordinator's progress and decisions. In choreography, document who emits and consumes each event, the transitions and how to detect a saga that has stopped advancing. Version contracts with [api-contract-compatibility](../api-contract-compatibility/SKILL.md).
- Identify the point after which reversal depends on another business operation or is no longer possible. Define when to advance to completion, compensate or route to reconciliation. Consider deadlines, effects on third parties and compensations that can fail.

## 2. Implement and instrument

- Use stable identifiers for the saga, steps and compensations. Persist transitions and protect concurrent updates with the project's transactional mechanism. Use an outbox when a local transaction must publish an event consistent with its write.
- Make steps and compensations idempotent. Handle duplicates, out-of-order events, late results and executor restarts. Allow bounded retries for transient failures. On an indeterminate outcome, check the source of truth before repeating or starting a compensation that depends on that outcome. Use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
- Record state, transition, attempt, time and next step with correlation identifiers. Expose metrics for late sagas, pending compensations and terminal failures. Restrict manual reprocessing to authorized actions and record who performed them.

## 3. Test and deliver

- Use an authorized environment with synthetic data and isolated dependencies. Test success, failure at each relevant step, a crash after writing and before publishing or confirming, duplicate or out-of-order messages, a timeout with an uncertain outcome and failure of the compensation itself.
- Confirm the final state in all services, the number of persisted effects and the ability to resume or reconcile safely. Use [service-resilience-testing](../service-resilience-testing/SKILL.md) for controlled failures and [automated-regression-testing](../automated-regression-testing/SKILL.md) for regressions.
- Deliver the design review, states and transitions, changes, failure matrix, results and the procedure for pending sagas, reporting risks and findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. State what was simulated, what was executed and what still depends on validation. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If checkout reserves stock and confirms payment but creating the shipment times out, first confirm whether the shipment was actually created. If the failure is recoverable, resume with the same identity. If cancellation is final and permitted, coordinate releasing the reservation and the refund according to the business rules. Keep the pending state if the refund remains indeterminate.

## Related skills

- [domain-state-machine-design](../domain-state-machine-design/SKILL.md) to model domain states and transitions.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
