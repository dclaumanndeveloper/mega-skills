---
name: pdf-accessibility-audit-and-remediation
description: "Use when auditing or remediating existing PDFs for PDF/UA and applicable WCAG 2.2 criteria, including scanned pages, tag trees, tables and interactive forms. Use para auditar e corrigir acessibilidade de PDFs existentes, OCR, tags, ordem de leitura, tabelas e formulários para leitores de tela."
---

# PDF accessibility audit and remediation

## Part 1 — Analysis and planning

1. Identify the document, revision, editable source, language, audience and target assistive technologies. Preserve the original. Record PDF version, digital signatures and editing restrictions. Do not bypass protections or send data to external services without authorization.
2. Confirm the PDF/UA-1 (PDF 1.7) or PDF/UA-2 (PDF 2.0) target and tool compatibility. Separately evaluate applicable WCAG 2.2 criteria using WCAG2ICT guidance. Justify exclusions and record the requested level.
3. Inventory born-digital, scanned and mixed pages. Compare rendered pages, extracted text and assistive reading. Look for missing, duplicated or garbled text, incorrect Unicode mappings and OCR errors in numbers, accents or symbols.
4. Inspect title, language and language changes, tag tree, heading hierarchy, lists, columns, notes, figures, contrast and magnification. Navigate tables, links, annotations and fields by keyboard. Distinguish reading order from tab order.
5. Run PAC or veraPDF with a supported profile on the original and keep results in the report. Record ID, file, physical page and label, object or tag path, criterion, impact and reproduction steps. State coverage and untested pages. Prioritize barriers to reading, form completion and access to essential information.

In **read-only mode**, write only reports. Do not apply OCR or save document changes. Use `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Fix the source and re-export when possible. Otherwise edit a versioned copy with a tool that preserves tags and fields. For signed documents, retain the official version intact and identify the derivative and any need for a new signature.
2. Apply OCR in the correct language only where needed. Check against the page image, remove duplicates and associate text with the logical structure. Preserve valid digital content and avoid rasterizing the entire document.
3. Repair semantic order, headings, paragraphs, lists, links and languages. Mark decorative content as artifacts. Write alternatives based on figure purpose and provide detailed descriptions or equivalent tables for complex charts.
4. Structure tables with Table, TR, TH and TD. Associate headers by scope or IDs and references according to complexity. Link controls to the structure, set accessible names and check values, states, required fields, errors and focus order.
5. Repeat validation on the copy with the same profile. Record versions, profile, failures and manual checks. Use a screen reader and keyboard to navigate headings, cells and fields. Enter synthetic data without submitting live forms. Check contrast and legibility under magnification.
6. Reopen the copy and compare content, appearance, links and field behavior with the original. Retest findings by ID. Separate fixed, pending and untested items. Leave conformance undetermined without sufficient manual and technical coverage.

## Delivery

For implementation, deliver the repaired copy and change log. For a review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode.
In a partial installation, render Markdown to A4 PDF with scope, summary, severity counts, page evidence, limitations and remediation plan. Check readability, tables and consistency across both files. If rendering fails, try another renderer and disclose pending work.

### Example

If a screen reader announces table values without column names, repair header associations and navigate cells across several rows to confirm context.

## Related skills

- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
