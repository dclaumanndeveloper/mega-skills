---
name: daisy-and-synchronized-epub-production
description: "Use when producing DAISY talking books or EPUB 3 Media Overlays with synchronized narration, SMIL timing and text highlighting. Use para criar livros DAISY ou EPUB 3 com narração sincronizada, arquivos SMIL, destaque do texto e navegação acessível."
---

# DAISY and synchronized EPUB 3 production

## Part 1 — Analysis and planning

1. Confirm edition, language, audience, target reading systems and requested formats. Check supported DAISY versions and Media Overlays features. Select a compatible full-text and audio profile and document limitations.
2. Preserve source text and recordings. Check reading order, chapters, sections, lists, images, descriptions, notes and page markers against the approved edition. Identify narration gaps and discrepancies.
3. Choose sentences or paragraphs as highlighting units. Assign stable IDs and map `ID | text fragment | audio file | start | end | status`. Plan navigation for notes, descriptions and reference pages without inventing page numbers.
4. Verify text, narration and distribution rights. Before processing voice samples for cloning, confirm consent for the work, language and use. Define samples and acceptance criteria for synchronization and navigation.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Use existing authorized narration, record or synthesize the approved edition. Run forced alignment against the final audio with timestamps relative to each audio file. Review low-confidence passages, repetitions and pronunciation changes. Realign after edits or encoding changes that affect timing.
2. Generate profile-specific SMIL from the map. Group sequences in reading order and pair each fragment with its audio interval in a `par` element. Resolve relative paths and IDs. Check nonnegative starts, ends after starts, actual duration, gaps, overlaps and intended text coverage.
3. For EPUB 3, link each narrated XHTML item to SMIL via the OPF manifest's `media-overlay` attribute. Declare resources, individual and total durations, table of contents and page list where applicable. Define `media:active-class` and CSS with contrast and a non-color cue. Preserve reading without audio.
4. For full-text and audio DAISY 3, generate DTBook, NCX, SMIL, audio and an OPF package with consistent references. For DAISY 2.02, use profile-specific NCC, HTML content and SMIL. Keep outputs separate and check navigation targets in each package.
5. Run EPUBCheck and Ace by DAISY on EPUB. For DAISY, use a validator supporting the selected version. Record tools, versions, warnings and errors. Fix and rerun. Do not claim conformance from automated checks alone.
6. Open each package in a compatible reader. Check highlighting and audio at the beginning, middle, end and transitions. Test pause, resume, speed changes, jumps by chapter, section and available page, notes and return. Verify keyboard and screen reader navigation. Record application limitations and pending tests.

## Delivery

Deliver requested packages, sync map, authorized editable sources and results per format and reader. Distinguish generated files, completed tests and unavailable checks.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limits. Check both files.

### Example

If highlighting runs ahead after a pause is removed, realign affected segments, update durations and test the transition to the next chapter.

## Related skills

- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md)
- [illustrated-childrens-book-production](../illustrated-childrens-book-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
