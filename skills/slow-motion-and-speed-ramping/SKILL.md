---
name: slow-motion-and-speed-ramping
description: "Use when planning high frame rate capture, cinematic slow motion, super slow motion or speed ramps synchronized to impacts and beats. Use para planejar gravações em alta taxa de quadros, câmera lenta e super lenta, rampas de velocidade e sincronização de impactos com batidas musicais."
---

# Slow motion and speed ramping

## Part 1 — Analysis and planning

1. Confirm the action to emphasize, target duration and output rate F. Inspect presentation timestamps with ffprobe. Compare capture rate C with file playback rate and check for in-camera slow motion. Identify variable frame rates, duplicates, cuts and blur.
2. For speed v relative to real time (1 = normal), plan C ≥ F/v to supply one unique real sample per output frame under uniform capture. Evaluate 60, 120, 240 fps or higher against resolution, light and recording limits. Document uncertainty about C.
3. For new footage, test a 180° shutter (exposure of 1/(2C) seconds), adjust lighting and aperture and check flicker, noise and motion clarity. Leave handles before and after the action for transitions.
4. Mark onset, impact, recovery and beats as `source time | output time | speed | transition | audio`. Anchor the output impact time. For constant speed divide real duration by v. For ramps integrate speed over output time and check available footage.

In **read-only mode**, deliver the map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Preserve originals and do not render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. For constant speed on real-time footage, use FFmpeg with `setpts=(PTS-STARTPTS)/v,fps=F`, replacing v and F with numbers. For already slowed footage use target speed divided by current speed as the divisor.
2. For ramps, add speed points in DaVinci Resolve and ease transitions on the retime speed curve. Recheck impact timing after each adjustment. Without Resolve, use the map to sample the source by timestamp for each output frame.
3. Prefer real frames. When samples are missing, compare the shot with and without RIFE interpolation before final rate conversion. Split at cuts and inspect occlusions, fingers, particles and outlines. If warping appears, ease the slowdown or preserve original cadence and document the decision.
4. Use OpenCV optical flow to locate motion discontinuities. Apply directional blur only where it improves fluidity and preserve impact detail. Inspect trails and double edges.
5. Keep music at its original duration, reposition effects at contact and treat speech separately, preserving pitch when requested. Check sync at onset, impact and end.
6. Decode the export. Compare duration, rate, frame count and event times against the map. Inspect transitions frame by frame and at normal playback for jumps, repeats and artifacts.

## Delivery

Deliver the speed map, requested video or project, capture and export settings and a list of segments containing synthetic frames. Record unavailable tools and pending checks.

### Example

One second captured at 120 fps and played at 24 fps with one output frame per captured frame lasts five seconds at 20% of real speed.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md)
- [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
