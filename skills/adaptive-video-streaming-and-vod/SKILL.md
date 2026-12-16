---
name: adaptive-video-streaming-and-vod
description: "Use when building adaptive bitrate video on demand (VOD), transcoding renditions, packaging HLS or MPEG-DASH with CMAF and testing player quality switches. Use para distribuir vídeo sob demanda com streaming adaptativo, definir taxas de bits e testar reprodução, troca de qualidade e pausas por falta de dados."
---

# Adaptive video streaming and video on demand

## Part 1 — Analysis and planning

1. Identify the approved master, devices, networks, languages, access requirements and playback targets. Use ffprobe to check duration, resolution, aspect ratio, cadence, color and tracks. Inspect static scenes, text and fast motion for source limitations.
2. Build a matrix of `device | protocol | codec | resolution | average and peak bitrate | audio | DRM`. Compare H.264, H.265, VP9 and AV1 against decoder support, container compatibility and cost. Include a compatible fallback for older devices.
3. Select rungs from 144p through 4K according to usable resolution and network conditions. Preserve aspect ratio and avoid upscaling. Compare representative excerpts at each rung and drop variants that add cost without perceptible visual improvement.
4. Estimate storage bytes as duration in seconds times summed average bitrates in bits/s divided by eight. Count shared tracks once. Estimate traffic from watch time and actual average selected bitrate including audio. Estimate compute hours from measured throughput per rendition and state assumptions.

In **read-only mode**, write only reports. Do not transcode, publish or change infrastructure. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Automate FFmpeg from the approved matrix in a versioned directory. Preserve originals. Align random access frames at the same segment boundaries across renditions and use closed GOPs. Verify actual timestamps including fractional frame rates.
2. Generate HLS VOD playlists and a static MPEG-DASH manifest as required. Share CMAF segments only when codecs, timing and encryption are compatible. Verify initialization files, references, durations, advertised bitrates and final segment completion.
3. Map alternate audio and subtitles by language, role and default selection. For DRM, configure the packager and authorized license service per device. Protect keys and tokens, test valid and expired sessions and record unavailable dependencies.
4. Configure object storage and CDN delivery with HTTPS, MIME types, CORS, range requests and caching consistent with access policy. For authorized publication, upload segments before manifests and retain the previous version for rollback.
5. Integrate native HLS, hls.js, Shaka Player or Video.js based on actual support. Enable automatic selection using throughput and buffer occupancy. Test slow connections, bandwidth drops and recovery, seeking, resume, language changes and sync across quality switches.
6. Monitor time to first frame, startup failures, quality switches and stall duration. Calculate rebuffering ratio as stall time divided by playing plus stalled time, excluding startup, seeks and intentional pauses. Compare against targets by device and network without logging credentials.

## Delivery

Deliver reproducible settings, requested manifests and segments, compatibility matrix and technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, costs, metrics, evidence, severity, actions and limits. Verify both files and note pending tests, publication or generation.

### Example

For a 1080p lesson, simulate a bandwidth drop and recovery. Verify that the player switches down without losing position, keeps subtitles synchronized and returns to a higher rendition once the network stabilizes.

## Related skills

- [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
