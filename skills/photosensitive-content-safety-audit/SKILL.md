---
name: photosensitive-content-safety-audit
description: "Use when screening audiovisual content for photosensitive seizure risks, analyzing general or red flashes, mitigating strobe effects and retesting exports. Use para auditar fotossensibilidade em vídeos e animações, detectar flashes, padrões visuais e efeitos estroboscópicos, corrigir e revalidar as saídas."
---

# Photosensitive content safety audit

## Part 1 — Analysis and planning

1. Preserve the original and identify version, duration, resolution, cadence, timestamps, color space, SDR or HDR, devices and viewing conditions. Record apparent size, distance, field of view, looping and layer combinations.
2. Scope applicable [WCAG 2.2](https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions) criteria. For TV, games, VR and LED walls, also confirm destination requirements and method limitations. A recording cannot measure physical display flicker.
3. Disable autoplay. Inspect the stream with ffprobe and decode all frames in presentation order with FFmpeg, preserving variable timestamps. Inspect regional metrics without playing suspect sequences. Global averages, scene cuts and sparse sampling can miss flashes.
4. Use a specialized analyzer supporting the color profile. Assess opposing transition pairs, relative luminance, saturated red and concurrent area in sliding one-second windows. Include edits, loop boundaries and overlays. Record tool, version, settings and coverage.
5. For criterion 2.3.1 (A), check limits of three general flashes and three red flashes in any second or the area exception in the normative definition. Compute area within the specified 10° visual field. For 2.3.2 (AAA), allow no more than three flashes in any second without an area exception. Mark results inconclusive without adequate tools or data.
6. Separately record high-contrast stripes, repeated inversions, brightness fluctuations and intense motion. These patterns alone do not establish a flash criterion failure. Locate each finding by ID, interval, region, measurement, criterion and severity.

In **read-only mode**, preserve media and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. On a versioned copy, remove pulses, reduce luminance or saturated red alternations, replace repeated cuts with gradual transitions and simplify patterns. Prefer fixing the source layer. Document each change and preserve readability, meaning and timing.
2. Test FFmpeg's `photosensitivity` filter on a copy if available and compatible. Check artifacts, color and duration. Treat filtering as mitigation requiring new measurements. Warnings and pause controls cannot fix an over-limit sequence.
3. Offer reduced-motion and static alternatives where relevant. For interfaces, honor `prefers-reduced-motion` and test default mode too. For games and broadcasts, rehearse critical combinations and prepare a flash-free fallback scene.
4. Repeat full analysis after compositing, resizing, frame rate conversion, tone mapping and compression on each delivered output. Compare measurements by ID, check for new intervals and record untested segments and scenarios. Avoid exposing photosensitive people to test the content.

## Delivery

Deliver requested corrected copies and the change log. For audits or reviews, generate a technical report in both `.md` and `.pdf` following project-review-router, with static evidence, before and after results when available and limits per output. Never guarantee zero risk.
In a partial installation, render Markdown to PDF with summary, severity, evidence, actions and limits. Verify both files and disclose generation failures.

### Example

Even if the last and first scenes pass separately, test the one-second window spanning the loop boundary.

## Related skills

- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
