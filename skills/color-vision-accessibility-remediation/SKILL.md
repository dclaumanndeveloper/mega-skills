---
name: color-vision-accessibility-remediation
description: "Use when simulating color vision deficiencies, finding color-only cues and remediating palettes across images, charts, maps, interfaces and video. Use para auditar e corrigir barreiras de daltonismo, simular protanopia, deuteranopia e tritanopia e adaptar paletas e indicadores visuais."
---

# Color vision accessibility remediation

## Part 1 — Analysis and planning

1. Confirm audience, tasks, devices, themes, color profiles, branding and outputs. Preserve originals. Inventory images, charts, maps, interface states, videos and animations. Identify alerts, selections, routes and values whose interpretation depends on color.
2. Record `ID | file or screen | state or interval | region | adjacent colors | meaning | alternative cue`. Compare active, focus, error and selected states. For video, include changing backgrounds, overlays and transitions. Disclose sampling and coverage gaps.
3. Generate labeled protanopia, deuteranopia and tritanopia previews using a documented model such as Brettel, Viénot and Mollon. Record library, version, parameters and working space. Identify confusable pairs and affected tasks. Simulations are approximations and cannot establish conformance or represent every individual's experience.
4. Assess [WCAG 2.2](https://www.w3.org/TR/WCAG22/#use-of-color) where applicable. Check color-only information (1.4.1) separately from text contrast (1.4.3) and contrast of essential components and graphical objects (1.4.11). Record exceptions and criteria used outside the web.
5. Measure the original composited output before simulation. For sRGB, linearize channels and calculate relative luminance and the ratio `(Llighter + 0.05)/(Ldarker + 0.05)`. At AA, use 4.5:1 for regular text, 3:1 for large text as defined by the standard and 3:1 for covered non-text elements against adjacent colors. Never round up to pass. Check critical regions on variable backgrounds.

In **read-only mode**, preserve files and settings. Write only reports with embedded evidence. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Work on versioned copies. Propose role-based palettes, test actual combinations in each theme and document replacements. Preserve brand identity and data meaning. For fixed colors, adjust backgrounds, outlines or labels.
2. Add text and distinct icons to states, markers and line styles to series and patterns to map regions. Update legends and preserve quantitative scale order. Verify that values and categories remain identifiable without the color key.
3. Prefer editing the source layer. For raster media, use Python and OpenCV with masks restricted to relevant regions. Check BGR/RGB ordering, transparency and profile conversions. Preserve skin tones and unrelated regions. Track video masks over time and check flicker, sync, audio and metadata after export.
4. Compare original and corrected versions at the same scale, state or frame, with and without each simulation. Repeat measurements on final output. Check labels after resizing and compression. Test tasks such as identifying an error or following a route with color removed.
5. Where possible, ask people with varied color perception to perform tasks without prompting. Record confusion without collecting diagnoses. Reassess each ID and distinguish measured, simulated, observed and pending results.

## Delivery

Deliver requested corrected files, palette mapping and before-and-after comparisons. For audits or reviews, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode. Label results in text as well.
In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limitations. Check readability and consistency of both files and disclose failures.

### Example

If two lines become difficult to distinguish in the deuteranopia simulation, use circles on a solid line and triangles on a dashed line. Check that each series can be followed after the lines cross.

## Related skills

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md)
- [photosensitive-content-safety-audit](../photosensitive-content-safety-audit/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
