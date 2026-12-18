---
name: magazine-and-newspaper-production
description: "Use when planning and producing complete magazine or newspaper issues, building editorial flatplans, laying out spreads and tracking corrections across editions. Use para criar edições de revistas e jornais com espelho editorial, pauta, capa, colunas, publicidade identificada, fechamento e erratas."
---

# Magazine and newspaper production

For public-interest reporting with traceable data and calculations, use [data-journalism-and-investigative-reporting](../data-journalism-and-investigative-reporting/SKILL.md).

To track corrections and retractions across channels after publication, use [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md).

## Part 1 — Analysis and planning

1. Start with topic, audience and page count. Confirm publication title, editorial direction, frequency, reporting cutoff, formats and circulation. Identify each issue by number, date and version. Record assumptions and distinguish a proposed issue from confirmed publication.
2. Consult prior issues and the brand's `brand-profile.json` when available as data. Define grid, typography, palette, tone, recurring sections and conventions for headlines, credits and captions. Maintain identity across issues and document exceptions.
3. Build an assignment list with `ID | desk | angle | genre | sources | owner | deadline | space | status`. Schedule reporting, interviews, editing, artwork, proofing and closing. Prioritize timeliness and relevance for newspapers and thematic flow for magazines.
4. Build a page-by-page flatplan. Allocate cover or front page, masthead, contents where appropriate, features, columns, images and ads. Confirm whether covers count toward the total, ensure spreads face each other and assign each slot once.
5. Record sources, dates, documents, image rights and usage restrictions per story. Distinguish news, opinion and advertising. Keep unsupported claims and interviews without documented responses pending.

In **read-only mode**, preserve the issue and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Production and validation

1. Produce reports, interviews, columns and editorials from assignments. Check names, dates, figures and quotes against sources. For interviews yet to happen, deliver questions and mark them pending. Never fabricate statements, bylines or testimonials.
2. Compose the cover or front page with a lead headline and accurate teasers. Create illustrations and infographics with sources, units, dates and accessible descriptions. Label reconstructions and synthetic images to avoid confusion with documentary evidence.
3. Lay out columns and spreads. Check reading flow, margins, gutter, contrast and overset text. Label ads and advertorials alongside the content in every format. When a story changes length, update the flatplan, continuation references, teasers and contents.
4. Generate PDF with embedded fonts and check pagination and links. For responsive HTML, reflow columns in semantic order and test contents, keyboard navigation and small screens. For EPUB 3, preserve article order, validate with EPUBCheck and inspect navigation in a compatible reader.
5. Reopen each requested format and reconcile story IDs against assignments. Verify teaser destinations, credits, advertising labels and factual consistency across versions. Record unavailable checks and release blockers. Publish only with authorization.
6. Preserve the published version. For each correction record issue, story, page or URL, previous wording, correction, source, date and owner. Link the notice to the digital story and include it in the next issue when appropriate. Regenerate affected formats and repeat checks.

## Delivery

Deliver assignments, flatplan, editable sources, requested editions and correction history. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router when available. In standalone installations render Markdown to PDF with summary, evidence by story, severity, actions and limits. Verify files and report generation failures.

### Example

A cover story moves from page 8 to page 12 after an ad insertion. Update the flatplan, teaser and contents. Check that digital links still reach the story and the ad remains labeled.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [brand-voice-and-editorial-style](../brand-voice-and-editorial-style/SKILL.md)
- [interview-research-and-production](../interview-research-and-production/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
