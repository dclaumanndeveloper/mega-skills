---
name: timelapse-and-hyperlapse-production
description: "Use when planning time-lapse intervalometer capture, stabilizing moving hyperlapse paths or processing day-to-night photo sequences and accelerated footage. Use para calcular intervalos de captura em time-lapse, estabilizar trajetórias de hyperlapse e tratar cintilação e transições entre dia e noite em fotos ou vídeos acelerados."
---

# Time-lapse and hyperlapse production

For slow motion and impact-synchronized speed ramps, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

## Part 1 — Analysis and planning

1. Identify the source (new capture, photos or video), event, real span T in seconds, output duration D, frame rate F in fps and resolution. Choose a locked camera for time-lapse or a path with a stable visual anchor for hyperlapse.
2. Compute N = round(D × F) and report actual duration N/F. To include both endpoints require N ≥ 2 and space shutter starts T/(N−1) seconds apart. Recalculate coverage if the timer rounds the interval. Divide path length by N−1 for equal steps.
3. Check that exposure, writing, movement and settling fit the shortest interval. Budget N times the average photo size plus copies and renders. Estimate battery runtime from hourly consumption measured under matching conditions and allow for delays.
4. Plan fixed focus, aperture and white balance, steady lighting and crop margins. For day-to-night transitions (Holy Grail), ramp shutter duration and ISO within the interval budget. Inspect the histogram for highlight clipping.

In **read-only mode**, deliver calculations, assumptions and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not trigger equipment, modify sources or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. For new capture, test a short sequence. Set an intervalometer or supported API to absolute target times with an N-shot limit. Verify each write and log missed shots without catch-up bursts. Without integration, provide times and positions to the operator.
2. Preserve originals. Sort photos by capture time and check numbering. Flag gaps and duplicates before renumbering working copies. For video, inspect presentation timestamps with ffprobe and sample N evenly spaced instants across the usable segment. Record repeats when frames are scarce.
3. For hyperlapse, track background features with OpenCV or Blender. Reject moving subjects, estimate transforms with RANSAC and smooth the path while preserving forward motion. Split shots with strong parallax and review tracking. Compute a common crop without empty edges.
4. To deflicker, compare luminance in stable regions against a smoothed temporal trend. Correct exposure jumps with gradual metadata-guided adjustments. Preserve natural darkening and inspect shadows, noise and clipped lights.
5. Assemble sequential copies with FFmpeg using `-framerate F` before `-i`, replacing F with the output rate. Export Full HD or 4K when supported by usable pixels after cropping. Otherwise report available resolution. Handle audio separately as requested.
6. Decode the result and verify N, rate, duration and resolution. Review endpoints, turns and transitions at playback speed for jumps, flicker, warping and anchor drift.

## Delivery

Deliver the capture plan, timestamp and file map, processing settings, requested video and limitations. Distinguish verified captures from steps requiring an operator.

### Example

To compress 1,195 seconds into 10 seconds at 24 fps, schedule 240 photos separated by 239 five-second intervals.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [stop-motion-animation-production](../stop-motion-animation-production/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
