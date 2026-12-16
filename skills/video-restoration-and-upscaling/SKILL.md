---
name: video-restoration-and-upscaling
description: "Use when restoring degraded footage, deinterlacing VHS transfers, reducing compression artifacts, flicker and noise, or testing AI video upscaling and frame interpolation. Use para restaurar vídeos antigos ou pixelados, desentrelaçar VHS, reduzir ruído e cintilação, ampliar resolução com IA e interpolar quadros."
---

# Video restoration and upscaling

For slow motion and impact-synchronized speed ramps, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

## Part 1 — Analysis and diagnosis

1. Locate the best available master, project and transfer. Preserve originals, record provenance and permissions and work on copies. Confirm destination, aesthetic intent and documentary fidelity requirements.
2. Inspect dimensions, pixel aspect ratio, cadence, field order, timestamps, color and tracks with ffprobe or equivalent. Check decoding errors. Step through motion to distinguish interlacing, telecine, duplicates and intentional holds.
3. Map pixelation, blocking, blur, noise, shake, flicker and damaged frames by segment. Compare capture, project and export. If only delivery is degraded, reencode from the master. For editable animation, fix textures, sampling and resolution at source and rerender.
4. Select samples with motion, cuts, faces, text and shadows. Estimate plausible gains and cost per minute. Separate correctable defects from missing information. Never promise lost detail recovery or attempt to reverse privacy redactions.

In **read-only mode**, deliver findings and a plan as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify media or run restoration.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Restoration and validation

1. Test short copies and log settings per shot. For VHS time-base instability, consider recapture with time-base correction before filtering. Reverse telecine only for confirmed cadence. Deinterlace true interlaced footage respecting field order. Preserve progressive segments.
2. Stabilize unintended shake with a crop limit and inspect edges. Correct flicker while retaining intentional flashes. Reduce blocking and noise gradually before sharpening. Preserve grain, lines and texture. Prefer recovering frames from another copy and timestamp synthesized replacements.
3. Compare conventional scaling and AI super-resolution at equal display size. Test Full HD, 4K or 8K according to destination, aspect ratio, source and resources. Reject false edges, changed letters, invented faces or unstable textures. Keep an archival version without generative reconstruction.
4. Interpolate to 60 FPS only when requested and consistent with intended motion. Split at cuts and protect held animation poses. Check occlusions, duplicates and warping. Preserve duration and audio sync.
5. Compare time-aligned before and after playback and 100% crops. Measure decode errors, duration, frame counts and audiovisual drift. Use PSNR, SSIM or VMAF only with a clean aligned reference at matching scale. Without one, document observed defects per segment and avoid claiming fidelity gains from generated details.
6. Roll back steps that introduce trails, halos or information loss. Process remaining footage with accepted settings. Reopen the restored master and check color, geometry, audio, subtitles and critical passages before final export.

## Delivery

Deliver the restored master, comparisons, metrics with methodology, reproducible settings, model versions, synthetic intervention log and limitations. If tools are missing, identify unperformed steps and provide the plan without claiming measured improvement.

### Example

For confirmed 30 interlaced frames per second with top field first, test `ffmpeg -i input.mkv -vf bwdif=mode=send_field:parity=tff:deint=all -c:v ffv1 test.mkv`. For 2 s expect 120 progressive frames and unchanged duration. Each field yields a frame without AI temporal interpolation.

## Related skills

- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [synthetic-media-provenance](../synthetic-media-provenance/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
