---
name: ebook-layout-and-publishing
description: "Use when typesetting manuscripts, designing book covers and interiors, exporting accessible PDF and EPUB 3 or validating Kindle editions with EPUBCheck and Kindle Previewer. Use para diagramar livros digitais, criar capa e miolo, exportar PDF e EPUB 3 acessíveis e preparar e-books para Amazon KDP, Google Play Livros e Apple Books."
---

# E-book layout and publishing

For a narrated edition organized by chapter, use [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md).

For sequential panel storytelling and vertical scrolling adaptations, use [comics-and-webtoon-production](../comics-and-webtoon-production/SKILL.md).

To develop an age-specific illustrated picture book story and artwork, use [illustrated-childrens-book-production](../illustrated-childrens-book-production/SKILL.md).

For children’s activity books and coloring pages, use [childrens-activity-and-coloring-books](../childrens-activity-and-coloring-books/SKILL.md).

For textbooks and workbooks with separate student and teacher editions, use [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md).

To plan and close a complete magazine or newspaper issue, use [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md).

To produce DAISY or EPUB 3 books with synchronized text and audio, use [daisy-and-synchronized-epub-production](../daisy-and-synchronized-epub-production/SKILL.md).

To collate witnesses and produce a scholarly edition in TEI XML, use [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md).

## Part 1 — Analysis and planning

1. Identify the approved version, language, audience, channels, formats and available tools. Preserve the original. Inventory chapters, notes, tables, illustrations, credits and links for comparison after conversion.
2. Prefer reflowable EPUB 3 for resizable text. Justify fixed layout when spatial relationships convey meaning and confirm store support. Plan PDF page size, margins and usable area separately.
3. Define heading hierarchy, typography, contrast, spacing and palette. Sketch the cover, title page, copyright page, interactive contents, chapter opener and a complex page. Check image licenses and font embedding rights.
4. Consult current official requirements for each requested store. Record source, date, supported formats, cover constraints, identifiers and required metadata. Flag unconfirmed requirements.

In **read-only mode**, deliver findings and a plan without modifying sources or generating editions. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a versioned copy. Map styles to hierarchical headings, lists, quotations and tables with headers. Set language and reading order. Describe informative images and mark decorative ones. Preserve approved wording.
2. Create a cover with title and author legible at thumbnail size. Export store variants. Apply reusable interior styles and generate contents from headings with unique anchors and note backlinks.
3. Build EPUB 3 with XHTML, CSS, navigation document, OPF manifest and spine. For reflowable books use relative units, responsive images and reader preferences. Check internal cover, language, identifier, title and author.
4. Export tagged PDF with selectable text, bookmarks, links and embedded licensed fonts. Check pagination, widows, orphans, blank pages, clipping, glyphs and tag order.
5. Run `epubcheck book.epub`. Fix errors, review warnings and rerun after changes. Check accessibility with Ace by DAISY when available and test navigation with a screen reader. Compare each file against the initial inventory.
6. Open the EPUB in Kindle Previewer to inspect KDP conversion. Also test in Google Play Books and Apple Books readers as available. Vary screen size, orientation, theme and font size. Inspect tables, images, contents and notes.
7. Package the supported submission file, cover, credits and metadata sheet per store. Never invent ISBNs or upload or publish without explicit authorization.

## Delivery

Deliver editable sources, build commands, editions and a store matrix with file, tool, version, result, evidence and pending checks. If a converter or reader is unavailable, specify what was not generated or tested. Never claim store approval from local validation.

### Example

For a manual with wide tables, test one chapter on a narrow screen with enlarged text. Split tables into column groups with repeated headers if needed, preserve values and revalidate EPUB and PDF.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

In a partial installation, apply the equivalent minimal checks and record what remained pending.
