---
name: digital-collections-and-iiif-publishing
description: "Use when digitizing cultural collections, cataloging digital objects with Dublin Core, aligning OCR or HTR and publishing searchable IIIF manifests. Use para digitalizar acervos culturais, catalogar objetos com Dublin Core, alinhar OCR ou HTR e publicar manifestos IIIF pesquisáveis."
---

# Digital collections and IIIF publishing

To collate witnesses and produce a scholarly edition in TEI XML, use [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md).

## Part 1 — Analysis and planning

1. Inventory collections, objects and pages with stable identifiers. Record physical order, recto and verso, dimensions, medium, condition, provenance, languages and scripts. Distinguish physical originals from supplied files.
2. Confirm reproduction and access rights per item, including images, metadata and transcripts. Separate restricted materials and those with uncertain rights. Require authorization for external processing and publication per destination.
3. Sample by medium and difficulty. Specify resolution at original size, color profile, lighting and focus, cropping and legibility criteria based on the smallest relevant detail. Refer fragile items to a conservator.
4. Map the local catalog to Dublin Core. Define required fields, controlled vocabularies, handling of unknown values, preservation formats and acceptance criteria for transcription and access.

In **read-only mode**, inspect available materials and write only reports. Do not capture, reindex or publish. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. With authorized equipment, run a pilot capture with a scale and color target. Without equipment, provide operator instructions and process only available files. Check orientation, sequence, missing pages and duplicates before scaling up.
2. Preserve originals and lossless masters with SHA-256 hashes. Generate derivatives in resumable batches keyed by ID. Record transformations, failures and mappings between masters, access images and pages.
3. Apply OCR to print and HTR to handwriting with script-appropriate models. Retain coordinates and raw text. Measure character error rate against human-transcribed samples. Review uncertain passages, mark illegible text and version corrections.
4. Export Dublin Core records with identifier, title, creator, date, subject, language, source and rights where known. Preserve uncertainty qualifiers and validate references and unique IDs.
5. Generate an IIIF Presentation API 3 Collection with one Manifest per object and one Canvas per view in original order. On each Canvas, use items for the image AnnotationPage with painting motivation on the annotation. Link the IIIF Image API 3 service and validate info.json and dimensions.
6. Link transcripts through annotations targeting Canvas regions with pixel xywh fragments. Adjust coordinates after cropping or rotation. Index only permitted text and connect search to the viewer. Check that each result opens the correct region.
7. In private staging, validate manifests, images and links. Test high-resolution zoom, keyboard controls, focus, screen reader access, descriptions and alternative text transcripts. Verify access restrictions on direct URLs, thumbnails and search.
8. Reconcile counts and hashes with the inventory. Simulate a missing file and resumption without duplicates. Publish only authorized versions after checks pass. Verify the destination and retain the previous version for rollback.

## Delivery

Deliver the inventory, capture profile, records, available masters, derivatives, manifests, viewer, index and results as scoped. List gaps and unexecuted tests. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

For a double-sided letter, create one Manifest with two Canvases. Search for a word on the reverse and check that the viewer highlights the correct line.

## Related skills

- [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md)
- [interactive-audio-guide-production](../interactive-audio-guide-production/SKILL.md)
- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
