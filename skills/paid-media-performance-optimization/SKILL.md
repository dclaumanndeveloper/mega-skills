---
name: paid-media-performance-optimization
description: "Use when analyzing paid media spend, ROAS, CPA, CPC, CAC and pacing to recommend bid and budget changes. Use para analisar gastos, ROAS, CPA, CPC, CAC e ritmo de investimento para otimizar lances e verba."
---

# Paid media performance optimization

## Part 1 — Analysis and planning

1. Obtain authorized spend, clicks, impressions, conversions, attributed revenue, new customers and total acquisition costs. Align currency, time zone, window and attribution model.
2. Confirm margin, break-even target, budget ceiling, conversion delay and minimum evidence for decisions. Exclude immature cohorts and flag missing data.
3. Separate tracking failures from real deterioration. Refer disputed conversion credit to attribution analysis before proposing cuts.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Aggregate compatible totals before dividing. Compute CPC as spend/clicks, CPA as spend/conversions, ROAS as attributed revenue/spend and CAC as total acquisition cost/new customers.
2. Use scripts/metrics.py for a single aggregate. Treat undefined ratios as unavailable. Compare spend to the dated plan and report volume alongside rates.
3. Segment by campaign, placement and device. Rank one change at a time by expected impact, uncertainty and reversibility. Keep within caps and avoid assuming linear returns.
4. Simulate reallocations with explicit assumptions. Record before and after budgets, review date, stop conditions and rollback. Monitor mature results after authorization.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver a metric table, pacing exceptions and ranked actions with evidence and confidence limits.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

## Local check

`python3 scripts/metrics.py --spend 500 --conversions 20 --revenue 2000`

Use one currency and period. For CAC supply --cost for total acquisition cost and --customers for new customers. Null indicates insufficient data.

### Example

With 500 spent, 20 purchases and 2,000 attributed revenue, report CPA 25 and ROAS 4x. Leave CAC unknown without new customer data.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [advertising-creative-testing](../advertising-creative-testing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
