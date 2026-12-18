---
name: web-content-archiving-and-preservation
description: "Use when archiving authorized web publications as WARC and WACZ, validating historical snapshots and testing offline replay. Use para arquivar páginas web autorizadas em WARC e WACZ, preservar versões históricas e validar a reprodução offline."
---

# Web content archiving and preservation

To digitize and catalog cultural collections with IIIF viewing, use [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm seed URLs, domains, paths, rights, destination and owner. List pages, articles, documents, images and external dependencies from authorized inventories.
2. Prioritize publications nearing removal, fragile external resources and dynamic content. Define which text, media, links and interactions must work offline for each page type.
3. Plan captures before changes and at intervals based on update frequency. Set rate, depth, duration, volume, access and retention limits.
4. Separate allowed, excluded and pending resources. Do not bypass access controls. Avoid recording cookies, credentials, sensitive parameters or unnecessary personal data.

In **read-only mode**, inspect existing inventories and archives. Write only reports, without capturing, rescheduling or repairing. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Configure a repeatable job with Browsertrix Crawler or equivalent, a clean profile and approved limits. Restrict requests and redirects to scope. For dynamic pages, wait for critical elements and load deferred resources without submitting forms.
2. Record responses in WARC and generate WACZ with indexes, page lists and metadata. Inspect headers and content before releasing the package. Isolate sensitive captures and restrict access.
3. Create a version per run without overwriting earlier snapshots. Record ID, UTC time, URLs, HTTP status, tool, sanitized configuration, exclusions and failures. Store the SHA-256 file manifest separately under protection and verify after each copy.
4. Validate WARC records, indexes and declared WACZ resources with compatible tools. Compare expected and captured URLs. List missing resources, error responses and truncated files even when hashes match.
5. Open the WACZ in an isolated local player with an empty cache and external access blocked. Check critical pages and samples per template against the agreed criteria. Record missing dependencies, visual differences and unavailable functions.
6. Compare versions by URL, text and resource hashes. Distinguish editorial changes from capture failures. Test corruption detection on a disposable copy. Restore from a verified replica or recapture with a new timestamp, preserving history.

## Delivery

Deliver the inventory, capture policy, authorized archives, manifest, differences and replay instructions. State what was tested and what remains pending. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

Before migrating a portal, preserve the story and its attachments. If a critical chart disappears offline, mark the capture incomplete even with a valid SHA-256 digest.

## Related skills

- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)
- [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
