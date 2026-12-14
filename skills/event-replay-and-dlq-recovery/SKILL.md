---
name: event-replay-and-dlq-recovery
description: Use when diagnosing dead-letter queues, planning event replay, or implementing and executing authorized message recovery. Use também para diagnosticar DLQs, planejar replay de eventos e executar recuperação autorizada de mensagens.
---

# Event replay and dead-letter queue recovery

Recover messages after checking the failure cause, consumer compatibility, and risk of duplicate effects. Use the platform's recovery mechanism where appropriate.

**Execution mode.** For reviews and audits, work in read-only mode and deliver findings and a prioritized plan. Change files, CI, deployments, or the environment only when the request explicitly authorizes implementation.

## 1. Diagnose and plan

- Confirm the environment, broker, queue, destination, time range, and owners. Inspect counts, metadata, and samples using a documented method. In RabbitMQ, verify whether inspection changes state, ordering, or delivery counts before using it. Protect payloads and personal data.
- Group messages by cause, version, age, and event type. Identify eligible messages, messages awaiting investigation, and messages for quarantine. Verify that the cause is fixed and consumers accept older contracts. Check business rule expiry, ordering, and dependencies.
- Define selection criteria you can verify, maximum volume, rate, destination, window, stop criteria, and who can authorize replay. Simulate the selection and rehearse in isolation. Confirm authorization before republishing real messages or advancing the recovery cursor.

## 2. Implement and execute

- Preserve original identity, correlation, and required attributes. Record replay attempts separately. Verify [idempotency and reconciliation](../idempotency-and-reconciliation/SKILL.md) and the deduplication window for old events. If it has expired, reconcile previous effects before replay.
- In RabbitMQ, use publisher confirms and verify routing as described in [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md). Acknowledge the source message after confirming delivery to the destination or transfer to durable intermediate storage. Account for and deduplicate messages if failure occurs between republishing and acknowledging the source. Reconcile uncertain outcomes and record checkpoints for resumption.
- Start with a pilot batch and verify the consumer's resulting effect. Respect rate, capacity, and ordering. Pause if errors, lag, or downstream pressure increase. Quarantine repeat failures according to policy to avoid replay loops.

## 3. Verify and deliver

- Test old events, duplicates, failure between publish and acknowledgment, invalid routing, and resumption. Reconcile counts for selected, routed, completed, duplicate, open, and quarantined messages. Verify the integrity of final effects.
- Deliver the assessment, plan, scripts or configuration, evidence, and outstanding work. Report findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Record the latest checkpoint and distinguish simulation, broker acceptance, and confirmed processing. In a partial installation, use equivalent minimum checks for unavailable related skills and record outstanding or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

After fixing the order consumer, select a pilot batch from the DLQ and verify the old schema is still accepted. Republish with the original IDs, confirm order processing, and expand in stages while the service stays within limits.

In a partial installation, apply the equivalent minimum checks and record any pending work.
