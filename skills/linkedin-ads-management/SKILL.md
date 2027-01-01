---
name: linkedin-ads-management
description: "Use when planning or configuring LinkedIn Ads B2B campaigns, ABM targeting, Matched Audiences, Lead Gen Forms and CRM handoff in Campaign Manager. Use para gerenciar anúncios B2B no LinkedIn Ads, segmentar empresas e cargos, configurar formulários de leads e integrar ao CRM."
---

# LinkedIn Ads for B2B acquisition

## Part 1 — Analysis and planning

1. Confirm Campaign Manager account, Page identity, billing currency, time zone, permissions for ads and lead retrieval, approved dates and spending ceiling.
2. Define the ideal customer profile (ICP) by region, industry, company size, job function, titles and seniority. For account-based marketing (ABM), separate priority accounts from broad prospecting.
3. Agree with sales on marketing-qualified (MQL) and sales-qualified (SQL) milestones, ownership, response time, sales cycle and the source of closed-won amounts. Set a cost per unique lead (CPL) target.
4. Choose native lead capture or website conversion. Check eligible formats, forecast reach, auction settings and platform rules for the account. Document assumptions behind budget and expected lead ranges.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Prepare paused Campaign Manager drafts. Map objective, account segment, bid, schedule, budget and conversion. Preview Sponsored Content, Document Ads or Video Ads with approved rights, mobile rendering, captions and destination.
2. For Matched Audiences, use permitted sources only. Check account matches, audience eligibility, expansion and exclusions for customers, employees and converted leads. Exclude sensitive targeting. Delegate retention and suppression rules to the remarketing skill.
3. Configure Lead Gen Forms with minimal fields, privacy notice, appropriate consent and confirmation link. Map campaign, creative, form version and response IDs to CRM fields. Test retries with an idempotent write and route failures to a restricted queue.
4. For website outcomes check Insight Tag consent and Conversions API event mappings. Verify the current LinkedIn deduplication contract before sending the same conversion twice. Separate form completion from qualified leads and sales.
5. Test synthetic submissions through assignment, MQL, SQL and closed-won in a sandbox with outreach disabled. Verify duplicates, revoked consent and unmapped leads. Send CRM routing changes to marketing-funnel-optimization.
6. Reconcile mature cohorts in one currency. Report unique leads, CPL, distinct leads reaching each milestone, unique won deals and attributed revenue/spend (ROAS). Flag unmatched records and attribution uncertainty. Distinguish revenue from profit.

## Operational boundaries

Use authorized data only. Without access, deliver local drafts. Require explicit authorization for external writes, uploads, activation and increased spend. Confirm account, currency, ceiling and dates. Check effective delivery status, record rollback settings and never include personal lead records in reports.

## Delivery

Deliver the ICP and ABM matrix, campaign settings, previews, form-to-CRM mapping, test evidence, cohort metrics and pending checks.
For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, use the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Run `python3 scripts/reconcile.py` for a synthetic LinkedIn Ads campaign with repeated Lead Gen Form responses. With BRL 500 spent, expect two leads, two MQLs, one SQL and one sale of BRL 2,000. CPL is BRL 250 and ROAS is 4x. Monetary fields ending in _minor use cents. This local example assumes one primary lead per deal.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [paid-media-remarketing](../paid-media-remarketing/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [marketing-funnel-optimization](../marketing-funnel-optimization/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
