---
name: scientific-graphical-abstract-design
description: "Use when designing or auditing a single-image graphical abstract or visual abstract for a scientific journal and adapting it for social media. Use para criar ou revisar resumos gráficos científicos em uma única imagem para periódicos e redes sociais."
---

# Scientific graphical abstracts

To produce a scientific video abstract with evidence for each scene, use [scientific-video-abstract-production](../scientific-video-abstract-production/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the manuscript version, data, tables and authorized figures. Identify journal, article type, language and outreach channels. Record the version used to avoid mixing findings from different revisions.
2. Check official journal instructions and the current template, including for Elsevier, Springer Nature or Wiley. Record URL, date, aspect ratio, dimensions, resolution, formats, file size limit, text restrictions, licenses and AI policy. Avoid publisher-wide assumptions. Flag unconfirmed requirements.
3. Extract objective, population or subject, method, comparison, primary result and uncertainty. Write the central message in one sentence. Map each number, symbol and visual relationship to its source figure, table or passage. Refer discrepancies to authors.
4. Sketch one composition with a clear reading path through context, method and finding. Prioritize what must survive reduction to a table-of-contents thumbnail. Remove secondary details while retaining limitations that affect interpretation.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Create an editable vector master with layers for illustrations, diagrams, flowcharts, data and labels. Use consistent shapes and strokes. Distinguish schematics from actual observations. Never fabricate data, experimental images or mechanisms.
2. Distinguish temporal sequence, association and causation. Explain ambiguous arrows and lines. Encode quantities proportionally and check groups, units, denominators, effect direction, rounding and intervals against the source.
3. Review the standalone image at final and thumbnail sizes. Check contrast, symbols, abbreviations and readability without relying solely on color. Write alt text conveying the comparison, finding and essential caveat.
4. Create separate social versions at the requested aspect ratios. Reflow elements to prevent cropping of labels and caveats. Include credit and a public reference where permitted. Respect embargoes and never submit or publish without explicit authorization.
5. Export vector SVG and PDF and raster TIFF and PNG as requested. Identify submission-compatible files. Calculate required pixels per axis by multiplying final inches by required pixels per inch. Changing metadata alone cannot restore detail.
6. Reopen each output and verify dimensions, file size, color profile, fonts, transparency, clipping and external dependencies. Compare against the master and paper. Fix the source and repeat validation. Record unperformed checks and never claim compliance with unknown rules.

## Delivery

Deliver the editable master, exports by destination, alt text, evidence map and checklist with open issues. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If the paper reports only an association between two variables, replace the causal arrow with a labeled comparison. Check that the caveat remains legible in the thumbnail.

## Related skills

- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [scientific-poster-and-conference-design](../scientific-poster-and-conference-design/SKILL.md)
- [science-communication-and-public-engagement](../science-communication-and-public-engagement/SKILL.md)
- [image-alt-text-audit-and-generation](../image-alt-text-audit-and-generation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
