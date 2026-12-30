---
name: google-ads-management
description: "Use when building Google Ads Search, Display, Shopping, Performance Max or YouTube campaigns and validating bidding settings. Use para montar campanhas de Pesquisa, Display, Shopping, Performance Max e YouTube no Google Ads."
---

# Google Ads campaign management

## Part 1 — Analysis and planning

1. Confirm customer ID, manager access, billing currency, time zone and conversion actions. Check primary versus secondary goals and account defaults.
2. Choose campaign type by search intent, feed readiness and creative formats. Identify linked Merchant Center or YouTube accounts where required.
3. Review network expansion, location presence, language, search partners and shared budgets. Record constraints on bid strategies.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. For Search, group keywords by intent, specify match types and negatives and test conflicting exclusions. Match responsive ads to final URLs.
2. For Shopping or Performance Max, validate feed diagnostics, listing groups, asset groups and URL expansion. For Display or YouTube, review inventory, exclusions and video eligibility.
3. Prepare paused campaigns with approved dates, budget and goals. Test redirects, auto-tagging and conversion import without counting the same sale twice.
4. Use validation-only requests where supported. Recheck policy status, bidding, network settings and budget sharing after any authorized change.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver campaign structure, inclusion and exclusion lists, validation evidence and rollback steps.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Prepare a local Search campaign and flag any negative keyword that blocks the main service.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [paid-media-performance-optimization](../paid-media-performance-optimization/SKILL.md)
- [advertising-creative-testing](../advertising-creative-testing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
