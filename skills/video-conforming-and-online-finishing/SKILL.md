---
name: video-conforming-and-online-finishing
description: "Use when conforming a locked offline edit to camera originals, rebuilding XML, AAF or EDL timelines and checking frame accuracy before grading. Use para conformar o corte aprovado, substituir proxies pelos originais de câmera e validar a montagem quadro a quadro antes da finalização online."
---

# Video conforming and online finishing

## Part 1 — Analysis and planning

1. Identify the locked sequence by version and obtain the timecoded reference video, guide audio, project or interchange file and proxy map. Record start, frame count, rational frame rate, drop-frame convention, resolution and pixel aspect ratio. Without an approved reference mark equivalence pending.
2. Inspect the supplied XML, AAF or EDL. Compare tracks and events against the original edit. List interchange losses, especially layers missing from EDL, nested sequences, multicam angles, titles, effects and speed curves.
3. Build a sheet of `event | track | record in and out | source ID | reel | source in and out | proxy | original | status`. Document whether out points include the last frame. Convert times using each clip's time base and check transition handles.
4. Use ffprobe or editor metadata to check cadence, resolution, orientation, channels, timecode and color space. Flag duplicate names, missing sources, variable frame rates, retimes and proxy-to-camera time offsets.

In **read-only mode**, write only reports. Do not import sequences into the project, relink files or render. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Reconstruction and validation

1. Duplicate the project in DaVinci Resolve or Premiere Pro and preserve the locked sequence. Import compatible interchange into a separate sequence or work on the native copy. Disable proxies, previews and low-resolution caches for verification.
2. Relink by source ID and mapping, cross-checking reel, timecode, duration and picture content. Verify take and angle. When multiple candidates remain, keep the event pending and record alternatives. Never match by filename alone.
3. Rebuild cuts, dissolves, freezes, reverses and speed ramps. Check source frames at the beginning, middle and end of retimes. Adapt sizing, crop and position to final resolution while preserving approved framing.
4. Replace temporary effects with approved finals. Check shot ID, frame range, handles, alpha channel and color transform. Document viewing LUTs and keep them separate from imagery delivered for grading.
5. Align reference and conform at the first action frame, accounting for slates. Compare frame by frame using overlays or differences in the editor or FFmpeg. Normalize scale and color only on comparison copies and exclude reference burn-ins from analysis. Inspect differences before classifying them.
6. Check both sides of each cut, total duration, guide audio sync and actual media paths after reopening the project. Record frame and cause for each discrepancy. Repeat comparison after fixes. Block handoff for residual proxies, ambiguous takes or unexplained deviations.

## Delivery

Deliver the conformed sequence when available, grading and mastering notes and an XLSX workbook of events, links and discrepancies. Generate the technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, version, coverage, evidence, severity, actions and limits. Verify files and totals. Report generation failures, missing tools and unchecked ranges.

### Example

Two cameras recorded C001 with identical timecode. Use reel and proxy mapping to identify the correct camera. Compare the first and last frames of the shot with the reference before confirming the link.

## Related skills

- [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
