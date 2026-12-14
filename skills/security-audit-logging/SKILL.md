---
name: security-audit-logging
description: "Use when designing or auditing security event trails for privileged actions, access decisions, and sensitive data operations. Use para criar ou revisar trilhas de auditoria de ações privilegiadas, decisões de acesso e operações com dados sensíveis."
---

# Audit trails for sensitive actions

## Part 1 — Reading and diagnosis

1. Inventory the operations that need evidence, such as authentication, permission changes, exports and administrative actions. Identify the authoritative source of each event and include delegated actions, automations, batches and asynchronous operations.
2. Build a matrix of action, actor, target, result, source and retention. Distinguish attempt, refusal, error, uncertain result and confirmed success. Define which fields are needed to investigate and which must be excluded because they hold personal data or secrets.
3. Trace event delivery through to storage and querying. Identify write, read and admin permissions, coverage gaps and points of loss. For each critical action, define whether it must be blocked when durable logging is unavailable or whether degraded operation is authorized.

In **read-only mode**, deliver the matrix, the observed coverage and a prioritized plan. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Emit structured events with a versioned schema, a stable identifier, the event time in UTC, source, authenticated actor, account or tenant when applicable, action, target, result and a correlation identifier. Preserve the link between the actor and any delegated identity. Record the ingestion time separately when collection is asynchronous.
2. Use an explicit allowlist of fields and serialize values as structured data. Exclude passwords, tokens, cookies, full payloads and personal information with no defined purpose. Apply the same policy to errors, resends and dead-letter queues.
3. Tie mandatory success events to the confirmation of the operation with atomic persistence where supported, for example through a transactional outbox. Record refusals and failures on a path that survives rollback of the main operation. Handle repeated deliveries with a stable identifier, bounded resends and reconciliation. Monitor lag, gaps and dead-letter queues.
4. Centralize the events with least privilege and separate writing, querying and administration. Protect against tampering with append-only storage or equivalent controls suited to the project. Configure retention, authorized deletion and auditing of access to the records.
5. Use synthetic data to trace successful, refused and delegated actions, including asynchronous tasks. Simulate collector outage, loss of delivery acknowledgement, duplication and restart. Prove the agreed behavior for critical actions, the recovery of events and the absence of secrets in logs and queues. Verify that identities without permission are refused modification and reading.

## Delivery

Deliver the coverage matrix, the schema, the access and retention settings, the test evidence and the procedure to recover deliveries. Record gaps and controls not yet verified.

See `../incident-monitoring-setup/SKILL.md` for alerts and `../incident-response/SKILL.md` for investigation and recovery. In a partial installation, use the project's equivalent mechanisms.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For administrative actions, record the actor, target, result and source of every permission grant and export, distinguish attempt, refusal and success, write the event together with the operation, protect the storage against alteration and block the critical action if the record cannot be written.

## Related skills

- [security-detection-engineering](../security-detection-engineering/SKILL.md) for building detections from the logs.

In a partial installation, apply the equivalent minimum checks and record what is pending.
