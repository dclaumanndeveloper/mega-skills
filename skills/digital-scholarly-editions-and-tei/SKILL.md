---
name: digital-scholarly-editions-and-tei
description: "Use when preparing digital scholarly editions, collating manuscript witnesses and encoding a critical apparatus in TEI XML. Use para criar edições críticas digitais, comparar testemunhos manuscritos e codificar variantes e aparato crítico em TEI/XML."
---

# Digital scholarly editions and manuscript collation

## Part 1 — Analysis and planning

1. Inventory each witness (manuscript, print or copy) with a stable siglum, institution, shelfmark, date, provenance, language, rights, folios and facsimiles. Separate consulted sources from indirect references.
2. Define audience, purpose and editorial method. Justify a base text or an unranked parallel presentation. Record uncertain authorship and dates without inferring missing facts.
3. Compare a sample and document rules for spelling, abbreviations, punctuation, deletions, additions and illegible passages. Preserve the diplomatic transcription when preparing a modernized reading.
4. Specify which variants enter the apparatus, passage citation rules, reviewers and acceptance criteria. Select a TEI P5 version and an ODD customization or compatible schema supporting the required modules.

In **read-only mode**, inspect sources and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Create XML in the `http://www.tei-c.org/ns/1.0` namespace. Document sources, contributors, editorial policy and revision history in teiHeader. Register witnesses in listWit with unique xml:id values and declare the apparatus method in variantEncoding.
2. Identify passages, pages and lines. Use choice with orig/reg or abbr/expan for alternative readings. Distinguish unclear, gap and supplied. Attribute conjectures to editors and record evidence and uncertainty.
3. Automatically align segments and words on normalized copies while retaining links to originals. Record tool, version and settings. Check differences against facsimiles to distinguish recognition errors, omissions and transpositions.
4. For internal parallel segmentation, group variants in app with rdg and use lem when a reading is adopted. Resolve wit pointers to registered witness IDs. Link notes to passages and citations to sources. Refer contested decisions for human review.
5. Link page breaks via facs to surfaces or zones and map them to authorized IIIF Canvases. Synchronize facsimile and transcription side by side. Provide text navigation when images are unavailable.
6. Validate XML with RELAX NG and the profile's Schematron rules, disabling external entity resolution. Test duplicate IDs, broken references, unknown sigla and misaligned pages. Reconstruct readings by witness and compare them with source transcriptions.
7. Generate HTML, PDF and EPUB as requested using versioned transformations. Check special characters, reading order, notes, variants and backlinks in each format. Run EPUBCheck on EPUB and record losses. Publish only with explicit authorization.

## Delivery

Deliver TEI sources, profile, witness table, apparatus, pending decisions, build commands, editions and results of tests performed. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If A reads “sea” and B reads “seal”, check both folios. Without a designated base text, attribute each reading to its witness without declaring either correct.

## Related skills

- [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
