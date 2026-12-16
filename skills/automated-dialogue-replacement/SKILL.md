---
name: automated-dialogue-replacement
description: "Use for automated dialogue replacement (ADR), spotting damaged production dialogue, cueing studio retakes and matching lip sync and room acoustics to picture. Use para regravar falas em estúdio no idioma original, preparar sessões de ADR e sincronizar diálogos substituídos com a imagem e a acústica da cena."
---

# Automated dialogue replacement (ADR)

## Part 1 — Analysis and planning

1. Identify cut version, start timecode, frame rate, drop-frame convention, sample rate and approved wording. Gather guide audio, isolated tracks, sound report and location ambience. Flag discrepancies between script and recorded dialogue.
2. Listen to each passage with and without picture. Mark noise, distortion, dropouts and unintelligible words. Compare boom, lavaliers, backups and alternate takes. Prefer recoverable production sound and justify each replacement. With only a final mix, assess the risk of losing other voices, music and effects.
3. Build a cue sheet with `ID | version | scene | character | in | out | approved text | reason | priority | status`. Note pauses, breaths, stressed syllables, emotion, intensity, mouth position and visible movements. Mark offscreen lines.
4. Group cues by performer and dramatic context. Select a clean reference from the same scene to compare mic distance, tone, background noise and reverberation. Plan handles around each cue and an entry signal for the performer.

In **read-only mode**, write only reports. Do not record or synthesize voices or alter the session. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Recording and validation

1. Duplicate the session and retain original audio on a separate track. Prepare playback loops with picture, guide dialogue and three count-in beeps in the performer monitor feed. Check latency and keep beeps out of recorded takes.
2. Record variations in pace, intonation and effort with the performer. Label takes by cue ID. For requested synthetic speech, confirm specific authorization for voice, wording and use with authorized-voice-cloning. Without authorization leave synthesis pending. Identify synthetic passages.
3. Select the performance for meaning and natural delivery in context. Align onsets, lip closures, pauses and phrase endings to picture. Adjust duration locally while preserving pitch. If speech sounds unnatural, choose another take or request a retake.
4. Replace only the necessary interval. Use short crossfades, retain breaths and maintain continuous room tone. Match level, EQ, early reflections and reverb tail to scene perspective. Check for original dialogue bleeding through other channels.
5. Compare original and replacement at matched levels, solo and in the mix. Inspect lip movements frame by frame and at normal speed. Check intelligibility, performance, sync, noise and edits. If picture changes, remap cue times before revalidation.
6. Export requested dry and processed lines with a common time origin. Reimport and check alignment, duration and channels. Record selected takes and open issues by ID. Without picture leave lip sync unverified. Without recordings deliver the cue sheet and session plan.

## Delivery

Deliver an XLSX cue sheet with lines, takes and checks and a technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, version, evidence, severity, actions and limits. Verify files and IDs and report generation failures.

### Example

A horn masks the last word of a sentence. Record the entire sentence to preserve intent, replace just the ending if the edit works and check street noise continuity.

## Related skills

- [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
