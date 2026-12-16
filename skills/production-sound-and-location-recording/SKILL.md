---
name: production-sound-and-location-recording
description: "Use when recording production sound on location, choosing boom and lavalier microphones, routing isolated dialogue tracks and monitoring takes. Use para captar som direto em locação, avaliar acústica, configurar boom, lapelas e gravadores multicanal e identificar falas que exigem regravação."
---

# Production sound and location recording

For studio replacement of damaged dialogue in the original language, use [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md).

## Part 1 — Analysis and planning

1. Read the script and shooting plan. Identify overlapping dialogue, movement, framing, changes in vocal intensity and required ambience. Confirm recording permission, delivery formats and equipment operators.
2. Listen at the location during planned shooting hours. Compare speech and silence at each position. Log reverberation, wind, traffic, ventilation, electrical noise and wireless interference. Test repositioning, wind protection and absorption. Without access, list measurements needed on site.
3. Select a boom microphone pickup pattern for reflections and off-axis noise. Plan movement clear of frame and shadows. Reserve lavaliers for wide shots or moving performers and check clothing noise and signal stability during rehearsal.
4. Map `scene | performer or source | microphone | input | isolated track | reference output | backup`. Check available channels, power, runtime, storage, timecode compatibility and a fallback for primary recorder failure.

In **read-only mode**, write only reports. Do not change settings or start recording. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Capture and validation

1. Configure equipment through an authorized compatible interface or provide operator instructions. Check mic or line inputs and model-specific power requirements. Follow production specifications or use 48 kHz, 24-bit PCM BWF as a starting point for video.
2. Label and arm pre-fader isolated tracks and a separate guide mix. Test the loudest speech with headphones and meters, allowing peak headroom. Check transmitter, receiver and preamp overload. A lower-gain safety track only protects against overload downstream of its split point.
3. When available, record on an independent device and play back tests from both recordings. Set the master clock, frame rate and drop-frame convention. Sync compatible devices and check drift after restarts and at the end of long takes. Use a visible and audible slate as an additional reference.
4. Before each take, verify active recording and identify scene and take. Monitor each channel for dropouts, distortion, rustle and handling noise. Capture room tone with the same setup and record ambience and wild lines in labeled files.
5. Replay suspect passages and compare boom, lavaliers and backup. Log file, channel, range, affected line and usable alternative. If all sources have compromised speech, identify the exact line to repeat while the crew is still on location.
6. Verify duration, channels, sample rate and timecode in finalized files. Preserve original tracks and hand off the channel map, offsets and issues to the media manager. Distinguish completed tests from proposed settings and pending operator tasks.

## Delivery

Deliver an XLSX sound log with channel, take and issue sheets and a technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, evidence, severity, actions and limits. Check files and links between takes and channels. Report generation failures.

### Example

A lavalier drops out during an answer. Check the same line on the boom. If clear and undistorted, identify the track and range for editorial and test the lavalier before the next take.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
