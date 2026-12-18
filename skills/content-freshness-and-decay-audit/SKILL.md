---
name: content-freshness-and-decay-audit
description: "Use when auditing content freshness and organic traffic decay across published archives, verifying stale claims, consolidating duplicate pages and scheduling editorial reviews. Use para auditar acervos publicados, identificar conteúdo desatualizado, links quebrados, contradições e queda de tráfego orgânico e planejar atualizações em lote."
---

# Content freshness and decay audit

To transfer an editorial archive between CMS platforms and validate the result, use [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md).

## Part 1 — Analysis and planning

1. Define channels, languages, period, owners and validity criteria. Reconcile authorized CMS exports, sitemaps and repositories by stable ID. Record canonical URL, title, audience, intent, publication, last substantive review, version and coverage. Preserve regional and historical variants.
2. Identify time-sensitive claims, statistics, prices, regulations, versions and instructions. Compare with primary sources applicable to the region and reference date. Record passage, source, access date, effective period and uncertainty. Distinguish historical facts from guidance still presented as current.
3. Check links and anchors within authorized scope using rate limits. Verify final destination and relevance even for 200 responses. Separate confirmed removals from blocks, authentication, throttling and temporary failures.
4. Group pages by topic and intent. Compare conflicting claims after checking period, unit, version and audience. Use similarity to shortlist candidates and confirm equivalence before recommending consolidation.
5. Compare organic clicks and impressions across equivalent complete periods by page and query. Check seasonality, demand, indexing and changes in measurement. Report absolute and percentage changes only with valid baselines. Flag missing data and avoid attributing declines to age without evidence.
6. Classify each item as keep, verify, update, consolidate or propose for archiving. Prioritize reader risk, reach and urgency. Record rationale, owner and due date. Route uncertain critical content to specialists even with low traffic.

In **read-only mode**, preserve pages, schedules and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Save the previous version and prepare changes by ID in copies or private drafts. Use authorized AI to propose source-backed corrections. Verify numbers, units, dates and links. Preserve attribution and original publication date. Document substantive changes in an editorial note.
2. When consolidating, choose a destination by reader intent. Preserve unique information, credits and references. Map old URLs and anchors to equivalent destinations. Prepare link and redirect changes without deleting originals or changing routes without authorization.
3. In WordPress or a compatible CMS, confirm permissions and revision support. Compare the current version with the inventory before writing. Skip conflicting concurrent edits. Pilot a small batch, preserve blocks and metadata and prevent duplicate drafts on reruns.
4. Verify differences, sources, rendering and navigation in preview. Test restoration in isolation. Publish only with authorization. After publication, check destinations and compare performance over another equivalent window while recording external factors.
5. Set reviews by risk, expiry and source changes. Configure authorized recurring tasks with an owner, time zone, reminder and key per item and cycle. Verify the next run and check for duplicates. Without scheduler access, deliver a proposed calendar and mark activation pending.

## Delivery

Deliver the prioritized inventory, evidence by item, batch changes and rollback, calendar and execution status. For reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode.
In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limits. Verify both files and disclose failures.

### Example

If an enrollment guide loses traffic after registration closes, compare the same period last year. Check the current official announcement before changing deadlines.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
