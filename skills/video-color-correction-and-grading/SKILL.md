---
name: video-color-correction-and-grading
description: "Use when correcting exposure and color continuity across video shots or applying a creative grade. Use ao corrigir cor entre planos e criar ou validar um estilo visual para vídeo."
---

# Color correction and visual continuity in videos

To simulate color vision deficiencies and repair color-dependent cues, use [color-vision-accessibility-remediation](../color-vision-accessibility-remediation/SKILL.md).

## Part 1 — Reading and diagnosis

1. Identify the source material, camera profiles, color space, transfer curve and delivery format. Check metadata and timeline settings. Record ambiguities before assigning a profile to the image.
2. Review the shots in sequence with waveform, RGB parade and vectorscope when available. Locate differences in exposure, white balance, contrast, saturation and skin tones. Choose reference shots per scene and identify intentional lighting changes.
3. Define the creative reference and the acceptance criteria for continuity, legibility in shadows and highlights and preservation of relevant colors. For audit requests, deliver the findings with timestamps.

## Part 2 — Production and validation

1. Preserve the original material and configure color management according to the confirmed profiles. Check the input and output transforms to avoid double conversions. With mixed sources, validate a sample from each camera or profile.
2. Correct exposure and white balance per shot and match adjacent shots according to the scene's lighting. Use the measurement instruments and play the cuts. Preserve differences motivated by the narrative and record losses already present in the source.
3. Apply the visual style in adjustable corrections. Review contrast, saturation, skin and reference colors before replicating the treatment. Check extreme shots and adjust exceptions without losing the coherence of the sequence.
4. Export with the color parameters and metadata the destination requires. Reopen the exported file and check cuts, shadows, highlights, skin tones and consistency with the timeline. If SDR and HDR versions are in scope, validate each in the appropriate playback environment.
5. Deliver the final version, the color parameters of the project and of the export and the review evidence. Record source, monitor or playback limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an interview recorded on two cameras, correct exposure and white balance to match the shots, apply the chosen visual style and check the result on the waveform monitors.

## Reference and related skills

- [Magnific](https://www.magnific.com/) as the video finishing reference.
- [professional-video-editing](../professional-video-editing/SKILL.md) for assembling and reviewing the shots.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) to check the export at the destination.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
