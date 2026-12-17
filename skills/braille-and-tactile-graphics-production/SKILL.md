---
name: braille-and-tactile-graphics-production
description: "Use when transcribing documents into braille, preparing BRF or PEF for embossers, or designing tactile maps and diagrams. Use para transcrever documentos em braille com Liblouis, preparar arquivos BRF e PEF para impressão em relevo e criar gráficos táteis, mapas e diagramas em SVG."
---

# Braille and tactile graphics production

To recover, convert and validate accessible equation structure, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

For accessible sheet music and braille music transcription, use [accessible-sheet-music-and-braille-notation](../accessible-sheet-music-and-braille-notation/SKILL.md).

To plan accessible signage for a physical space and check route continuity, use [accessible-wayfinding-and-signage](../accessible-wayfinding-and-signage/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm audience, language per passage, country, purpose, reading experience and target medium. Consult the local authority and record the braille code, edition and contraction rules. In Brazil, check Grafia Braille para a Língua Portuguesa and subject-specific standards.
2. Preserve the original. Check extracted text and OCR against the source, especially signs, subscripts and numbers. Inventory headings, lists, notes, tables, formulas and figures with IDs and source pages.
3. Decide with readers which spatial relationships require tactile graphics and which data are clearer in a description, list or table. Plan cross-references between text, keys and plates.
4. Identify the embosser, converter, driver, paper, margins, cells per line, lines per page, single or double-sided output and graphics capability. Confirm accepted formats and physical limits with the manufacturer. Mark output provisional without a confirmed profile.

In **read-only mode**, preserve originals and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Select a Liblouis table matching the confirmed code and language. Record the version and table file. Test accents, numbers, punctuation and contractions against reference examples before batch processing. Route unsupported passages to a specialist.
2. Preserve mathematical and scientific expression structure. Apply the verified subject code and check fractions, exponents, units and grouping with a qualified transcriber. When splitting tables, repeat headers and retain each value's row and column association.
3. Paginate transcribed text with a braille formatter. Separate print and braille page numbers. Export BRF with target-compatible cell encoding or PEF with Unicode braille cells in XML. Prevent driver retranslation. Reopen files, validate structure and check width, height, breaks and references.
4. Draw SVG plates at physical scale with orientation, outlines, distinguishable textures, short labels and a key. Simplify detail while preserving relevant relationships. Split dense layers across aligned plates. Check spacing, collisions and braille labels after conversion for the chosen tactile process.
5. Compare samples and all critical passages against the source. Use back-translation only as a diagnostic. With authorization, emboss a full-size proof and check dots, margins, interpoint alignment and texture discrimination by touch.
6. Request review by qualified transcribers and ask braille readers to locate a section, interpret values and follow relevant routes. Log errors by ID, correct and retest. Mark each missing physical or reader check as pending.

## Delivery

Deliver requested BRF, PEF and SVG files as supported, editable sources, print profile, translation tables used and page map. Distinguish digital checks, physical proofs and human approvals. List unavailable artifacts.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limits. Check both files.

### Example

If street names obscure intersections, use short keys and a separate legend. Ask a reader to follow the route on the embossed proof.

## Related skills

- [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
