---
name: payment-disputes-and-chargebacks
description: "Use when processing payment disputes and chargebacks with deadlines, evidence, and ledger reconciliation. Use para implementar ou revisar disputas e chargebacks com prazos, evidências e conciliação contábil."
---

# Payment disputes and chargebacks

## Part 1 — Review and planning

1. Map provider dispute states, reason codes, response deadlines, and authoritative records. Identify original payments, partial refunds, dispute amounts, fees, currencies, and settlement references.
2. Define who can review evidence and decide whether to accept or contest. Record business deadlines separately from provider deadlines, and specify escalation and handling of expired cases. In read-only mode, deliver the state map and operational gaps.

## Part 2 — Implementation and validation

1. Use verified provider events and reconcile against the provider record. Persist stable dispute and event IDs per provider account, apply valid transitions, and resolve duplicates, stale events, and missing updates without assuming arrival order.
2. Build a restricted case queue with deadlines, owners, evidence requirements and audit records. Minimize sensitive information and verify provider acceptance of evidence. Require authorized decisions before submitting or conceding disputes. Reconcile ambiguous submissions before retrying.
3. Use [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) to record debits, fees, and reversals exactly once. Reconcile to settlement records, including partial disputes, prior refunds, and late decisions. Preserve existing entries and post explicit correcting entries.
4. Test duplicate and out-of-order events, missed deadlines, partial refunds before disputes, submission timeouts, and decisions in both directions. Deliver the workflow, case and ledger mappings, reconciliation results, and pending checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Receive the same chargeback notification twice, verify a single debit, then reconcile a reversal when the provider resolves the dispute in the merchant's favor.

In a partial installation, use equivalent ledger procedures and record unresolved items.
