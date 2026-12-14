---
name: cross-system-data-reconciliation
description: "Use when investigating inconsistent records across systems on demand or implementing recurring reconciliation, alerts, and authorized repairs. Use também para investigar registros inconsistentes entre sistemas sob demanda ou implementar conciliação recorrente, alertas e reparos autorizados."
---

# Cross-system data reconciliation

Use the first part for read-only diagnosis and planning. Use the second to implement recurring checks and prepare or perform authorized repairs.

## Part 1 — Reading, diagnosis, and planning

- Confirm environments, sources, owners, accounts, keys, and fields to reconcile. Identify the source of truth for each field and business state based on existing contracts. Use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) to trace sources and transformations.
- Compare records at the same logical point using snapshots, checkpoints, or closed windows as supported. Record the time zone, allowed lag, extraction coverage, and unavailable sources. Normalize formats, currencies, precision, and states according to documented rules. Treat missing, duplicate, or ambiguous keys as insufficient evidence for repair.
- Classify results as consistent, expected lag, missing records within a complete slice, confirmed discrepancies, or cases awaiting evidence. Report the slice, counts, impact, sanitized evidence, and proposed actions. For on-demand diagnosis, deliver the report without changing the systems.

## Part 2 — Implementation, testing, and authorized repair

- Version rules and configure a persistent runner where available. Track checkpoints by source, account, and window. Allow a window to be rerun without duplicating findings or alerts. Alert on persistent discrepancies according to policy and report collection failures separately. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) to configure the authorized destination.
- Dry-run repairs. Record eligible items, expected and current state, proposed operation, volume limit, stop criteria, and recovery. Require authorization for the defined environment and slice. Route missing evidence or source conflicts for review.
- Reread record versions before applying repairs. Use conditional writes to preserve concurrent updates. Prefer an authorized domain operation and preserve repair identity across attempts using [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Consult the source of truth before retrying an uncertain result.
- Test consistent records, lag, incomplete extraction, ambiguous keys, confirmed discrepancies, concurrent changes, and repeated repairs in isolation. After an authorized run, compare the slice again, record effects, and keep inconclusive cases pending.

## Deliverables

Deliver matching criteria, the difference report by category, applied authorized repairs with before-and-after evidence, and unresolved discrepancies.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a payment provider reports a confirmed payment while the order is pending, match the transaction reference, verify amount and currency, and wait for the agreed lag window. If the discrepancy persists, dry-run the local update. After approval, apply the state transition with a stable key and verify that the order has not changed since diagnosis. Repairing the local projection preserves the confirmed charge.

In a partial installation, apply the equivalent minimum checks and record any pending work.
