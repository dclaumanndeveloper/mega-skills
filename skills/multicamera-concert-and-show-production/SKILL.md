---
name: multicamera-concert-and-show-production
description: "Use when directing multicamera concerts and stage shows, switching live camera feeds to musical cues, solos and choreography, or synchronizing lighting and LED walls. Use para dirigir shows e espetáculos multicâmera, automatizar cortes pelo repertório, solos e coreografia e sincronizar luz e painéis de LED."
---

# Multicamera concert and show production

To project animations onto physical surfaces and calibrate projectors, use [projection-mapping-and-immersive-visuals](../projection-mapping-and-immersive-visuals/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the setlist, script, stage plot, rehearsal, audio inputs and destinations. Confirm recording, broadcast, music and excerpt rights by platform. Identify who approves live changes.
2. Mark bars, phrases, solos, movement, dialogue, improvisation and blackouts per song or scene. Build a table with `ID | observable cue | primary shot | backup | move | lighting/LED | audio | return`. Use visual or spoken cues for passages without a steady beat.
3. Place cameras by axis, sightline and travel path. Keep a continuous wide shot. Assign close-ups and ensemble coverage without moving the backup camera alongside the primary. Plan crew communications and readiness checks.
4. Define frame rate, timecode reference, video sync and audio clock. Plan isolated camera recordings, program feed and separate vocal, instrument and audience tracks. Estimate storage, redundancy and sync tolerance per output.

In **read-only mode**, preserve media, consoles and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. At soundcheck, align cameras and recorders using a shared reference or slate. Measure offset and drift across rehearsal. Check genlock or frame synchronizers separately from timecode. Compensate for each path's latency and verify recorded output.
2. Rehearse cues with lighting and video crews. Test exposure, color, flicker, banding and LED wall moiré in actual shots. Coordinate shutter and refresh settings. Prevent screen feedback loops and log intentional blackouts.
3. Use AI to suggest highlights from isolated tracks, movement and the setlist. Automate preview cuts at phrase or action changes with a minimum shot length. Exclude obstructed, unfocused or repositioning cameras. Preserve complete gestures and avoid cutting on every beat.
4. Validate rules in rehearsal before enabling authorized program switching. Keep immediate manual override. If the order changes, suspend the sequence, select a safe shot and resume at the next confirmed cue ID.
5. Build a multichannel mix independent of the house mix. Align microphone phase and delay, balance vocals, instruments and ambience and check peaks, loudness and mono compatibility. Keep audio continuous through switches.
6. Prepare the streaming feed, on-demand program and reframed vertical clips. Check the beginning, middle, end, solos, percussion and lip sync in each version. Simulate camera loss and tempo changes. Log offsets in frames and retest after adjustments.

## Delivery

Deliver the camera plot, cue sheet, timecoded switch log, mix, authorized versions and results per output. Distinguish produced assets from instructions and pending tests. Do not operate equipment or publish without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

If the guitarist extends a solo, hold the shot while usable. Prepare the vocalist on another camera and cut on the actual vocal entrance.

## Related skills

- [professional-video-editing](../professional-video-editing/SKILL.md)
- [event-scripting-and-stage-management](../event-scripting-and-stage-management/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
