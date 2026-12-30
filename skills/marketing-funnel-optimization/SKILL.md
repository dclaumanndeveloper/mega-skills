---
name: marketing-funnel-optimization
description: "Use when improving lead qualification, CRM stage transitions, sales handoffs and paid lead-to-sale conversion after capture. Use para otimizar o funil de vendas após a captação, qualificação de leads, repasse comercial e conversão no CRM."
---

# Marketing funnel optimization in CRM

## Part 1 — Analysis and planning

1. Start at accepted lead capture. Route form or page design to conversion-optimization-and-landing-pages. Map source, owner, qualification, opportunity, sale and loss in the CRM.
2. Define unique lead and deal keys, stage entry times, reopens, disqualification reasons and response targets. Separate duplicates from genuine repeat purchases.
3. Build cohorts by acquisition date and channel. Allow for the sales cycle and mark open deals as pending. Avoid comparing immature cohorts with closed periods.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Compute unique transitions, median time in stage, response breaches and loss reasons. Identify the highest-impact handoff bottleneck by volume and value.
2. Draft routing, qualification and escalation rules with named owners and fallback queues. Test them on synthetic leads in a CRM sandbox with outbound contact disabled.
3. Simulate duplicates, unavailable owners, reopens, opt-outs and delayed sales. Check that each opportunity is counted once and suppress unauthorized outreach.
4. Compare lead-to-sale rates and revenue by mature cohort after rollout. Pass qualified offline conversion definitions to the tracking skill.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver the CRM stage map, cohort table, routing tests, service targets and rollback procedure.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Of 100 accepted leads, 60 qualified and 12 bought. Report 60% qualification, 20% qualified-to-sale and 12% overall.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md)
- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
