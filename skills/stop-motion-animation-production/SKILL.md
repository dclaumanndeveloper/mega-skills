---
name: stop-motion-animation-production
description: "Use when planning stop motion animation, capturing claymation, puppets or physical cutouts and assembling numbered photo sequences. Use para planejar animação em stop motion com massinha, bonecos, recortes físicos ou objetos, fotografar poses e montar sequências fotográficas."
---

# Stop motion animation production

To compress real events into a time-lapse or hyperlapse, use [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md).

## Part 1 — Analysis and planning

1. Determine whether to capture new poses or ingest existing photos. Check script, audio, duration, resolution and frame rate. Record set scale, miniature placement, supports and continuity marks per shot.
2. Prepare an exposure sheet with `shot | inclusive start and end frames | photo ID | pose | displacement | mouth | sound`. Space poses along motion arcs. Tighten spacing to slow down and mark holds and contacts.
3. Multiply seconds by fps and round to the agreed whole frame. The sum of photo durations in frames must match this total. Count distinct IDs for usable photos and budget references and retakes separately.
4. Plan a tripod, manual focus, exposure and white balance. Compare brightness and registration across successive stills of the stationary set under steady lighting. Capture a clean plate without puppets or supports for compositing.

In **read-only mode**, deliver the sheet and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not trigger the camera, modify sources or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Production and validation

1. For capture, anchor puppet bases, mark cutout pivots or use shaping guides for clay. Overlay the previous image in Dragonframe and check each pose after the operator physically moves the subject.
2. Automate shutter release only on supported cameras after the operator signals hands clear. Verify the photo opens and matches the pose before advancing. On failure keep the pose and retry with a new ID. Use manual release without integration.
3. Start here for existing photos. Preserve originals, sort numerically within shots and reconcile files against the sheet. Separate retakes and flag unexpected gaps or duplicates. Resolve ambiguities before filling or dropping frames.
4. On copies, correct drift against fixed marks and reduce flicker using a region under constant light. Preserve intentional camera moves and lighting changes. Mask supports in Blender using the registered clean plate and inspect edges and shadows.
5. Set exposures in OpenToonz from the sheet. For consecutive photos held two frames each at 24 fps, use FFmpeg with `-framerate 12` before `-i` and output filter `-vf fps=24`. For mixed holds, build a temporary image per output frame and read at delivery rate.
6. Align mouth shapes to guide dialogue phonemes and sound effects to contacts. Review decoded output frame by frame and at speed. Check count, duration, sync, continuity and unwanted hands or supports.

## Delivery

Deliver the exposure sheet, file map, requested sequence or video, settings and pending retakes. Distinguish completed steps from those requiring unavailable hardware or software.

### Example

Four seconds at 24 fps require 96 frames. Holding each pose for two frames without extra pauses requires 48 distinct photos.

## Related skills

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
