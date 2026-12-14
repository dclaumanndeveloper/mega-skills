---
name: privacy-rights-and-consent-management
description: "Use when implementing or auditing data subject requests (access, correction, portability, erasure) and consent records for personal data under LGPD, GDPR, or similar laws. Use para implementar ou auditar pedidos de titulares (acesso, correção, portabilidade, eliminação) e o registro e a revogação de consentimento."
---

# Data subject rights and consent management

## Part 1 — Review and diagnosis

1. Map where a data subject's personal data resides, including databases, files, logs, caches, search indexes, analytics, email, backups, and processors. Use `../data-lineage-catalog/SKILL.md` when a catalog exists. Identify the key that links records to the same subject and where it is missing or inconsistent.
2. Inventory current request workflows, including intake, identity verification, deadline, owner, and fulfillment records. For consent, record the purpose, presented text and version, date, source, lawful basis when determined by legal counsel, and withdrawal path.
3. Compare how each system handles withdrawal or erasure requests. Check propagation to replicas, derived data, queues, exports, external processors, and model training or memory. Identify retention obligations that prevent erasure and record the affected categories, reasons, and deadlines.

In **read-only mode**, deliver the matrix `Right or purpose | Systems holding data | Action by system | Gap` and record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Refer questions about lawful bases and statutory deadlines to legal counsel.

## Part 2 — Implementation and validation

1. Model requests with type, verified subject, status, deadline, owner, and history. Verify identity before delivering or deleting data and collect the minimum evidence necessary. Reject or limit third-party requests without verifiable authorization.
2. For access and portability, assemble a structured, machine-readable package from authoritative sources. Exclude other subjects' data and secrets. Deliver it through an authenticated, expiring channel and apply `../data-loss-prevention/SKILL.md` to exports.
3. Propagate corrections and erasure to all mapped systems and processors. Keep an execution record without retaining erased data in it. Respect retention obligations and use `../data-retention-lifecycle/SKILL.md` for batch deletion and expiring copies. Prevent backup restores and reprocessing from reintroducing erased records.
4. Record consent as an immutable, versioned event per purpose. Enforce it at the point of use, including analytics, communications, and sharing. Apply withdrawal immediately to new operations and propagate it to queues and already claimed jobs. Retain evidence of prior consent according to policy.
5. Test in isolation with synthetic subjects. Cover duplicate requests, unverified identity, multiple systems, active retention obligations, withdrawal during processing, backup restore, and approaching deadlines. Verify erasure across systems, exports, and search and confirm that retained records have documented reasons.

## Deliverables

Deliver the request workflow, systems matrix, consent record model, test evidence, rollout and rollback plan, and pending checks by system, processor, and workflow.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an erasure request, verify identity, remove or anonymize personal data in the primary database, search index, and analytics, request deletion by the email processor, and record the invoice retention deadline. Verify that backup restoration reapplies erasure before reopening reads.

See `../security-audit-logging/SKILL.md` for audit trails and `../ai-agent-memory-governance/SKILL.md` for agent memory.

## Related skills

- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) for assessing privacy impact before building.

In a partial installation, apply equivalent minimum checks and record pending items.
