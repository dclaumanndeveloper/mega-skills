---
name: content-syndication-and-feed-management
description: "Use when auditing or generating editorial RSS 2.0, Atom and JSON Feed endpoints, integrating CMS updates, HTTP caching and WebSub notifications. Use para auditar, gerar e monitorar feeds editoriais RSS, Atom e JSON Feed, distribuir conteúdo por WebSub e evitar duplicações."
---

# Content syndication and editorial feed management

## Part 1 — Analysis and planning

1. Inventory sources, CMS platforms, routes, formats, consumers and identifier history. Record per feed `URL | language | category | author | eligibility | window size | frequency | owner`. Verify combined filters match the intended audience.
2. Confirm republication rights, attribution and media permissions. Choose excerpts or full text per channel. Exclude drafts, private content, future scheduled items, internal fields and credential-bearing URLs. Keep restricted content out of public feeds.
3. Compare existing feeds with the published source. Check HTML discovery, HTTP headers, duplicate IDs, dates, ordering, links, attachments and latest item freshness. Record failures by URL and ID with sanitized evidence.
4. Plan stable identity by source, item and editorial variant. Preserve previous IDs during migrations. Define handling for edits, removals, category changes and sync failures. Agree on availability and publication-to-distribution delay targets.

In **read-only mode**, write only reports. Leave CMS settings, caches, subscriptions and hubs unchanged. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. For WordPress, assess native feeds, filters and the REST API. For headless CMS platforms, use the published content API with pagination and authenticated events. Normalize IDs, absolute URLs, titles, languages, authorship, dates and media. Sanitize HTML and serialize XML and JSON with appropriate libraries.
2. Generate requested formats. In [RSS 2.0](https://www.rssboard.org/rss-specification), keep stable `guid` values and set `isPermaLink="false"` for opaque IDs. In [Atom](https://www.rfc-editor.org/rfc/rfc4287), use permanent IRI identifiers and `updated`. In [JSON Feed 1.1](https://www.jsonfeed.org/version/1.1/), use string IDs and `content_text` or `content_html`. Follow each format's date and MIME type rules.
3. Process incremental revisions, ignore duplicate events and verify current source state before applying late events. Rebuild affected old and new feed windows using IDs to break ties. Validate before atomic replacement. Reconcile periodically with the source and invalidate cached copies of withdrawn items.
4. Add HTML discovery links with `rel="alternate"`. Configure Cache-Control, representation-specific ETags and Last-Modified based on actual feed changes. Prioritize If-None-Match over If-Modified-Since for conditional GET. Test bodyless 304 responses for matching validators and 200 with the new version after changes.
5. For [WebSub](https://www.w3.org/TR/websub/), advertise `rel="hub"` and `rel="self"` in Link headers. Notify the hub through its supported method only after confirming the new version is available. Test subscription, delivery and renewal in isolation. Bound retries and retain polling as a fallback.
6. Validate syntax, required fields and rendering in compatible feed readers. Test accents, links, media, edits without duplicates, removal and hub outages. Monitor HTTP responses, parsing failures, discrepancies and lag relative to the source. Distinguish publishing inactivity from stale feeds.

## Delivery

Deliver configuration, endpoints, results per format, monitoring and rollback instructions. Never restore revoked content or promise deletion of copies already received. Require authorization for publication and external notifications.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limits. Verify both files.

### Example

When an article changes category, verify removal from the old feed, inclusion in the new one and retention of the same ID in the general feed.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [podcast-production-and-distribution](../podcast-production-and-distribution/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
