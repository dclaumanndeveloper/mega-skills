---
name: music-and-effects-international-mixing
description: "Use when preparing a fully filled international music and effects (M&E) mix for dubbing, restoring missing production effects and checking dialogue bleed. Use para preparar trilhas internacionais de música e efeitos para dublagem, reconstruir sons perdidos e verificar resíduos de fala."
---

# International music and effects mixing (M&E)

## Part 1 — Analysis and planning

1. Confirm approved picture and original mix versions. Obtain distributor requirements for formats, channel order, levels, start, duration and optional tracks. Mark unknown requirements pending.
2. Inventory dialogue, music, effects, Foley, ambience, production sound and reverb returns. Check sync, sample rate and routing. Listen to the reference with and without the dialogue stem to find production effects lost with speech.
3. Map each occurrence as `ID | scene | in and out | event | source | decision | replacement | status`. Identify speech in radios, televisions, crowds and echoes. Follow recipient rules to retain, remove or deliver singing, breaths, efforts and background voices on optional tracks.
4. Prefer isolated recordings and clean alternatives. With only a final mix, flag risks of transient loss, dialogue bleed and musical distortion. Plan scene-level checks before accepting automated separation.

In **read-only mode**, write only reports. Do not modify the session, separate sources or render audio. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Reconstruction and validation

1. Duplicate the session and preserve the reference. Assemble music and effects without dialogue intended for replacement. Check auxiliary sends and shared returns. Preserve effects in the center channel and inspect all channels for speech.
2. When needed, test AI-assisted separation on copies of representative excerpts. Compare both output and removed material against the original. Reject unwanted intelligible speech, metallic artifacts or lost events. Record tool, settings and affected ranges.
3. Restore missing footsteps, cloth, props and ambience with clean production sound, Foley or licensed effects. Align contacts to picture and match perspective, panning, reverb and background continuity. Avoid doubling events already in effects stems.
4. Prepare stereo, 5.1 or 7.1 versions according to source and delivery needs. Check order, polarity, rear channels and LFE where applicable. Label format conversions. Preserve approved dynamics and check the stereo downmix.
5. Listen to the full M&E against picture and inspect flagged passages by channel. Check for gaps under dialogue, vocal residue, ambience cuts, artifacts and sync. Compare against the reference at matched levels. With isolated dialogue available, test recombination without doubling reconstructed sounds.
6. Export the M&E and required independent stems with common start and duration. Keep optional elements separate. Reimport files and verify channels, duration, levels and sync. Keep missing coverage and unwanted speech open and record which checks were possible.

## Delivery

Deliver requested audio files, an XLSX workbook of events, channels and open issues and a technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, version, evidence, severity, actions and limits. Verify files and reconcile IDs across formats. Report generation failures.

### Example

Muting dialogue removes the sound of a door closing. Recover the impact from another take, align it to visual contact and check that the reverb tail contains no words.

## Related skills

- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
