---
name: image-alt-text-audit-and-generation
description: "Use when auditing, generating or fixing image alt text in bulk across sites, source code and CMS libraries, including multilingual alternatives and complex graphics. Use para inventariar imagens, auditar e gerar textos alternativos contextuais em lote em sites, repositórios e CMS, com OCR e revisão multilíngue."
---

# Bulk image alt text audit and generation

## Part 1 — Analysis and planning

1. Scope authorized pages, repositories, CMS collections, languages, access roles and states. Record revision and coverage. Compare source and rendered pages, including lazy loading, dynamic components, linked images, SVG and informative CSS backgrounds.
2. Automate collection per occurrence with `ID | file or URL | selector or block | asset | language | role | current text | accessible name | status`. Group repeated assets for visual analysis while keeping independent decisions per use. Separate assets lacking known context.
3. Apply relevant [WCAG 2.2](https://www.w3.org/TR/WCAG22/#non-text-content) criteria, including 1.1.1 and, for controls, 4.1.2. Distinguish missing attributes, intentional empty values, inaccurate descriptions and redundancy. Review nearby text, captions, link targets and computed control names.
4. Classify each use as informative, decorative, functional or complex. Prioritize unnamed controls and missing essential information. Route ambiguous cases, sensory tests and CAPTCHA to specialized review. Do not send private assets to external services without authorization.

In **read-only mode**, preserve code, files and CMS content. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Use authorized multimodal AI and OCR to draft alternatives in the page language. Check names, numbers and visible text against the source. Do not infer identities or sensitive traits. Keep accurate descriptions and flag uncertainty for human review.
2. Convey relevant meaning for informative images. Use `alt=""` for decorative `img` elements. When an image is the sole content of a link or button, ensure its accessible name communicates the action or destination without duplicating existing labels.
3. For charts and infographics, provide brief identification and a referenced nearby long description or accessible table. Verify units, trends and values. Move essential CSS background information into semantic content. Check informative SVG names in the accessibility tree.
4. Preview each batch with previous value, proposal, rationale and language. Use format-specific parsers for HTML, JSX, TSX, Vue and Markdown. Preserve expressions, escape characters and edit translation sources. Pass text per occurrence to shared components.
5. In WordPress or compatible CMSs, distinguish media library defaults from saved block values. Apply authorized changes to copies or drafts, check for concurrent revisions and retain rollback data. Avoid bulk overwrites of shared assets and do not publish without authorization.
6. Reprocess pages and compare by ID and language. Use a screen reader to test critical controls and samples by class, template and language. Check that decorative items stay silent, announcements are unique and long descriptions are reachable. Rerun to detect unintended changes and record pending checks.

## Delivery

Deliver requested changes, occurrence inventory, rollback instructions and counts of fixed, preserved, pending and unverified items. For audits or reviews, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode.
In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limits. Verify both files and disclose generation failures.

### Example

A magnifying glass alone in a button can supply the name “Search”. When the same button already contains visible “Search” text, leave the image's `alt` empty and verify the action is announced once.

## Related skills

- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
