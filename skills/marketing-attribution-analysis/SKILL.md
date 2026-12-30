---
name: marketing-attribution-analysis
description: "Use when reconciling cross-channel conversion credit, overlapping ad platform claims and marketing attribution models against actual orders. Use para conciliar atribuição de vendas entre canais, conversões duplicadas nas plataformas e modelos de crédito por pedido."
---

# Marketing attribution analysis

## Part 1 — Analysis and planning

1. Collect authorized touchpoints, platform reports and confirmed orders. Specify timestamp, currency, cancellation rules, identity permissions and coverage gaps.
2. Choose the source of truth and one eligible order per transaction key. Separate modeled platform counts, view-through claims and deterministic click paths.
3. Declare lookback windows, direct traffic policy, tie breaking and eligible channels. Compare like periods and time zones. Never infer identity through fingerprinting.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Join permitted touchpoints before each sale, discard late or ineligible events and retain an unattributed bucket. Keep platform claims separate from reconciled sales.
2. Compare first-touch, last eligible click and linear credit on the same orders. Assign exactly one unit per eligible order per model, including unattributed orders.
3. Reconcile total credits and net revenue by currency. Test overlapping claims, refunds, missing IDs, repeated touches and boundary dates. Explain residual differences.
4. Quantify sensitivity to windows and model choice. Attribution allocates observed credit. Use a separate controlled study for causal lift.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver a reconciliation ledger, model comparison, unattributed share, coverage limits and decision implications.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Meta and Google each claim one sale of 100. With two eligible clicks, linear credit assigns 50 to each and total revenue remains 100.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [paid-media-performance-optimization](../paid-media-performance-optimization/SKILL.md)
- [marketing-funnel-optimization](../marketing-funnel-optimization/SKILL.md)
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
