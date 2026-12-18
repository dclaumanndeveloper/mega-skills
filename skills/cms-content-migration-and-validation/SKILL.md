---
name: cms-content-migration-and-validation
description: "Use when migrating editorial archives between CMS platforms, converting content models, preserving media and URLs or validating incremental imports. Use para migrar conteúdo entre CMS como WordPress, Strapi, Drupal, Ghost e Contentful, converter blocos, reconciliar acervos e retomar lotes sem duplicar registros."
---

# CMS content migration and validation

To preserve browsable versions of web publications before or after changes, use [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md).

## Part 1 — Analysis and planning

1. Detect source, destination and versions from manifests, sanitized configuration, exports and authorized APIs. Confirm read, write, pagination, draft, locale and revision capabilities. Document connector limitations before proposing a transfer.
2. Inventory pages, posts, documents, media, authors, categories, tags and custom fields by site, type, locale and status. Map dependencies, translations, hierarchies, embeds, licenses, permissions, schedules and time zones.
3. Define `source type and field | target | transformation | validation | expected loss`. Identify URL collisions, unsupported blocks and circular references. Map authors to approved identities without copying credentials or escalating privileges.
4. Plan a baseline copy and increments by revision or stable cursor. Define the editorial cutoff, deletion handling, backups, acceptance criteria and rollback. If the source lacks deletion tracking, compare complete inventories and flag missing items for review.
5. Dry-run conversion without writing to either CMS. Report counts and differences for a sample covering drafts, private content, translations and complex pages. Block items that would lose access restrictions or essential data.

In **read-only mode**, write only reports. Do not change content, routes or schedules. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

For WordPress, evaluate WXR or REST and verify media file availability. For Drupal, use JSON:API for exposed entities. For Strapi, check permissions and relation population in the API. For Ghost, verify JSON import and export formats. For Contentful, map environments, models and locales through the Content Management API. Without a unique key or idempotency mechanism, hold uncertain writes for manual reconciliation.

1. Implement version-specific adapters using supported interfaces. Start in restricted staging with notifications, scheduled publishing and external webhooks isolated. Track stable source key (site, type, ID and locale), revision, hash, target ID, status and prior version per batch.
2. Migrate permitted taxonomies and media. Check type, integrity, credits, captions and contextual alt text. Verify protection at direct file URLs. Create nonpublic records, then resolve references and cycles using the ID map.
3. Convert HTML, Markdown and structured blocks with appropriate parsers. Preserve headings, lists, tables, anchors and SEO metadata. Sanitize untrusted active content and flag unsupported blocks. Rewrite internal links using the map. Retain URLs where possible and prepare 301s only for permanent moves to equivalent destinations.
4. Batch requests with rate limits and bounded retries. After an uncertain write, look up the source key before retrying. Verify by reading back before marking success. Persist failures for resumption and advance the cursor only after accounting for every item. Isolate concurrent editing conflicts.
5. Automate comparison by key, counts, normalized fields and relationships. Test rendered pages, links, anchors, canonical URLs, redirect chains and loops, keyboard and screen reader access. Compare anonymous and authenticated access. Simulate interruption and rerun without duplicates.
6. Rehearse restoration in isolation. Before authorized cutover, stabilize edits, apply the final delta and reconcile again. Activate approved routes, visibility and schedules only after acceptance. Monitor failures and roll back using batch history while preserving later edits. Do not delete the source.

## Delivery

Deliver adapters, field, ID and URL mappings, batch results, losses, pending items and resume and rollback instructions as scoped. Distinguish simulation from live execution.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limits. Verify both files.

### Example

If a page creation request times out, look up its source key at the destination. If exactly one page matches, verify its revision and recover the ID before resolving links.

## Related skills

- [content-freshness-and-decay-audit](../content-freshness-and-decay-audit/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md)
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
