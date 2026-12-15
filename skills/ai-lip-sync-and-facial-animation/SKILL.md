---
name: ai-lip-sync-and-facial-animation
description: "Use when generating audio-driven lip sync and facial animation for 2D or 3D characters, aligning phonemes to visemes or correcting mouth shapes. Use para sincronização labial e animação facial por IA a partir da fala, mapeamento de fonemas para visemas e ajuste de expressões em personagens 2D ou 3D."
---

# AI lip sync and facial animation

## Part 1 — Analysis and planning

1. Gather final dialogue per speaker, transcript, language, regional variant, script, character and cut version. Check voice, likeness and external processing permissions. Use authorized recordings or synthesis. Never attribute fabricated speech to real people.
2. Identify clip start, frame rate, cuts, speed changes, noise, overlaps, pauses and breaths. Separate speakers and assign each segment to the correct character. Mark offscreen speech and hidden mouths.
3. Inspect neutral pose, 2D mouth drawings or 3D controls for lips, jaw, tongue, eyelids and gaze. Record limits and channels already driven by motion capture. Assign layer ownership per region to prevent double transforms.
4. Choose a language-compatible aligner. Plan a sample with fast speech, pauses and expression changes. Use rhythm, intonation, emphasis and scene direction to propose emotions without assuming the speaker's emotional state.

In **read-only mode**, deliver findings and a plan as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify audio, rig or animation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Align the reviewed transcript to audio with a forced alignment model. Record `speaker | start | end | phoneme | viseme | confidence | adjustment`. Listen for names, accents and uncertain passages. Realign each dub using its own recording.
2. Map sounds to visible shapes for the language and character. For Portuguese, test closed lips for /p b m/, lower lip near upper teeth for /f v/ and rounding for /u/. Group equivalent shapes and blend transitions according to neighboring sounds. Preserve brief closures.
3. At constant frame rate and normal speed, compute each frame as `start frame + round(seconds from audio start × fps)` using the exact rate. Never accumulate rounded durations. For variable rates or retimed segments, use presentation timestamps and the edit map. Review events sharing a frame.
4. In 2D, select drawings or interpolate deformers. In 3D, generate editable control or blendshape curves. Coordinate jaw, lips and tongue without tooth intersections. Relax articulation in silence while preserving breath and expression.
5. Animate brows, gaze, blinks and microexpressions on a separate layer following scene intent. Limit conflicting combinations, maintain gaze targets and avoid periodic blinking or movement on every syllable.
6. Play the preview and final export at normal speed and frame by frame. Compare closures and releases against speech at the start, middle and end. Measure offsets in frames and milliseconds accounting for planned anticipation. Correct constant delay on the facial layer, investigate timebase drift and realign local errors. Retest after export.

## Delivery

Deliver per-language alignment tables, control map, editable animation, preview and before-and-after measurements. Document limitations and manual corrections. If a model, rig or renderer is unavailable, deliver available work and identify estimated timings and pending checks.

### Example

If speech starts at frame 100 at 24 fps, an event at 0.5 s lands on frame 112. For a /p/ release there, check the preceding closure and opening into the following vowel.

To create original keyframed body acting from a script, use [character-keyframe-animation](../character-keyframe-animation/SKILL.md).

To draw 2D action frame by frame and time each drawing on an exposure sheet, use [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md).

To rig layered artwork and reuse motion across shots, use [2d-character-rigging-and-cutout-animation](../2d-character-rigging-and-cutout-animation/SKILL.md).

## Related skills

- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
