---
name: paid-media-remarketing
description: "Use when building consented retargeting audiences, exclusion rules, recency windows and frequency controls for paid ads. Use para criar públicos de remarketing, janelas de recência, exclusões de compradores e controle de frequência."
---

# Paid media remarketing

## Part 1 — Analysis and planning

1. Identify behavior, audience source, purpose, legal basis, retention and platform rules. Exclude sensitive categories and audiences ineligible for personalized advertising.
2. Define entry and exit events, recency windows, purchase exclusions, consent withdrawal and deletion deadlines. Hashing alone does not grant permission.
3. Estimate eligible reach after exclusions. Check minimum audience sizes and whether expansion can reach users outside the intended group.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Build mutually exclusive rules from newest to oldest. Give suppression priority over inclusion. Use synthetic IDs to validate membership before any authorized sync.
2. Test boundaries, delayed purchases, repeat visits, returns, opt-outs and duplicate records. Expire stale entries and verify removal in each destination.
3. Map audiences to the channel skills. Configure supported frequency caps or monitor frequency and fatigue with explicit pause thresholds.
4. Measure incremental recovery with an eligible holdout where feasible. Pause synchronization if purchase or consent feeds are stale.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver a rule matrix, synthetic membership tests, suppression evidence and a refresh schedule without personal lists.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Set up remarketing audiences for shoppers who left without paying. Create cart windows of 0–7 and 8–30 completed days. Verify that a buyer or opted-out visitor belongs to neither.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [meta-ads-management](../meta-ads-management/SKILL.md)
- [google-ads-management](../google-ads-management/SKILL.md)
- [tiktok-ads-management](../tiktok-ads-management/SKILL.md)
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
