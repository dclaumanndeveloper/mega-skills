---
name: video-quality-control-and-export
description: "Use when inspecting or exporting vertical and horizontal videos for social platforms or other delivery targets. Use ao revisar qualidade e exportar vídeos verticais e horizontais."
---

# Video quality control and export

To master or verify a DCP for theatrical projection, use [digital-cinema-mastering-and-dcp](../digital-cinema-mastering-and-dcp/SKILL.md).

For IMF delivery of films and series to streaming distributors, use [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md).

For adaptive HLS or MPEG-DASH delivery of recorded video, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

To coordinate scene-specific feedback and client approval of video cuts, use [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md).

To rebuild an approved cut from camera originals before finishing, use [video-conforming-and-online-finishing](../video-conforming-and-online-finishing/SKILL.md).

To assess and mitigate flash and strobe risks, use [photosensitive-content-safety-audit](../photosensitive-content-safety-audit/SKILL.md).

## Part 1 — Reading and diagnosis

1. Identify the master, the timeline and the destinations. Check each channel's current specifications for aspect ratio, resolution, frame rate, codec, audio and caption formats. Record the approved settings for each delivery.
2. Inspect the file with ffprobe or an equivalent tool. Check duration, resolution, aspect ratio, rotation, frame rate, color space and tracks. Play at normal speed and examine scenes with motion, fine detail and cuts at delivery scale.
3. Record problems with timestamps, including pixelation, unplanned frozen frames, cuts, unreadable captions and sync drift. Compare with the master to locate the source. For review requests, deliver the findings and the proposed fixes.

## Part 2 — Export and validation

1. Use the best available master. Fix defects at the source or in the timeline when needed. Avoid successive recompression and change the frame rate, resolution or color space only when the destination or the fix requires it.
2. For vertical Shorts, Reels and TikTok videos, check framing, subject position and the areas the interface may cover. For horizontal YouTube versions and other deliveries, validate composition and legibility at the destination resolution. Review the reframing shot by shot when converting between formats.
3. Export with documented parameters per destination. Validate audio tracks, peaks, intelligibility and sync, plus embedded or separate captions as requested. Check the timestamps after cuts or conversions.
4. Inspect and play each exported file. Check the start, middle, end and the passages with earlier failures. For animations, verify that the intended motion appears in the scenes. If an authorized preview exists on the platform, compare playback after processing and record the differences.
5. Deliver the files per destination, the export parameters and the result of the checks. Record source defects and checks that remained pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before exporting a video for social networks, check the audio, legibility on a small screen and the safe margins, export in vertical and horizontal ratios and verify the final file on the device.

If degradation persists in the best available source and rerendering the scene is impossible, use [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md).

## Related skills

- [professional-video-editing](../professional-video-editing/SKILL.md) to fix problems in the edit.
- [narrated-animated-video](../narrated-animated-video/SKILL.md) to review the animation's motion and scenes.
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md) to review audio and caption versions per language.
- [live-streaming-production](../live-streaming-production/SKILL.md) to run live broadcasts.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
