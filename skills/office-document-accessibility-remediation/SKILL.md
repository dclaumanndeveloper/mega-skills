---
name: office-document-accessibility-remediation
description: "Use when auditing or fixing accessibility barriers in existing Word DOCX, Excel XLSX and PowerPoint PPTX files while preserving editable content and functionality. Use para auditar e corrigir acessibilidade de documentos Office editáveis, estilos, tabelas, gráficos, textos alternativos e ordem de leitura para leitores de tela."
---

# Office document accessibility audit and remediation

To recover, convert and validate accessible equation structure, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

## Part 1 — Analysis and planning

1. Detect DOCX, XLSX or PPTX from the main part content type in `[Content_Types].xml` and the document relationship in `_rels/.rels`. Check the extension. Set aside mismatched, protected or signed files for authorized handling. Do not run macros or refresh external links.
2. Preserve originals. Record revision, application, version, audience, assistive technologies and applicable criteria. Inventory content, comments, tracked changes, formulas, links, embedded objects and interactive features for later comparison.
3. Run the application's Accessibility Checker when available. Also inspect language, structure, contrast, reliance on color, alternative text, link names, reading sequence and keyboard navigation. Record coverage and unavailable tests.
4. Assign each finding an ID. Locate the barrier by file and heading or paragraph, worksheet and range, or slide and object. Describe the affected task, reproducible evidence and impact-based severity. Prioritize barriers that prevent reading or operation.

In **read-only mode**, preserve files and settings and write only reports. Use `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Work on versioned copies in the original format. Choose an editor that preserves inventoried features. If the tool drops components, revert the copy and document the manual repair needed. Do not automatically accept tracked changes.
2. In Word, apply semantic heading styles in logical order and native lists. Mark table headers, check floating object sequence and test heading navigation in the Navigation pane.
3. In Excel, give sheets and tables clear names, make headers and units explicit and identify inputs without relying on color. Provide equivalent data for charts. Check references, external dependencies and validation rules before renaming or unmerging cells.
4. In PowerPoint, give each slide a unique title, use placeholders and adjust sequence in the Reading Order pane. Preserve visual stacking order. Check media captions, animations and actions in slide show mode.
5. Describe the purpose of informative images and mark only decorative elements as decorative. Fix contrast and ambiguous labels. Use a keyboard and screen reader to locate a section, identify the column of a value and navigate a slide as applicable.
6. Reopen each copy in the target application and rerun the checker. Compare text, appearance, relationships and functionality with the baseline. In Excel, verify formulas, named ranges and results using identical inputs, distinguishing cached values from recalculations. Investigate unexpected changes before delivery.
7. Retest each ID and record fixes, pending work and limitations per file. Without sufficient manual tests, mark assistive technology validation pending even if the checker reports no errors.

## Delivery

For implementation, deliver corrected editable copies and a change log. For audits or reviews, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode.
In a partial installation, render Markdown to A4 PDF with summary, scope, severity counts, per-file evidence, limitations and remediation plan. Check readability and consistency of both files. If needed, try another renderer and disclose pending work.

### Example

If a spreadsheet conveys losses only in red, add a text indicator while preserving the numeric value. Check the screen reader announcement and dependent totals.

## Related skills

- [spreadsheet-modeling-and-automation](../spreadsheet-modeling-and-automation/SKILL.md)
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
