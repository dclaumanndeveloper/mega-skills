---
name: immersive-video-and-vr-production
description: "Use when producing immersive VR180 or 360° video, stitching panoramas, aligning spatial audio or preparing playback for YouTube 360, Meta Quest and WebXR. Use para criar vídeos imersivos de 180° ou 360°, unir imagens panorâmicas, sincronizar áudio espacial e validar reprodução em realidade virtual."
---

# Immersive video and VR production

For hemispherical Dome Master production for planetariums, use [fulldome-and-planetarium-production](../fulldome-and-planetarium-production/SKILL.md).

## Part 1 — Analysis and planning

1. Identify audience, duration, footage, camera or 3D engine, rendering budget and devices. Determine whether viewers look around from a point or need to walk. Conventional spherical video supports rotation. Free translation requires a navigable scene or another spatial representation.
2. Choose 180° or 360° coverage and mono or stereoscopic imaging. Check current player requirements for projection, eye layout, resolution, frame rate, codec, audio and metadata. Record versions and decoder limits.
3. Build a spatial script with `time | camera position and height | initial heading | action | visual or sound cue | transition`. Allow time to locate action. Avoid forced turns, sudden acceleration and tilted horizons.
4. Map lenses, overlap zones, nearby objects, microphones and crew. Plan a parallax test and conceal private information in every direction. For virtual environments define scale, lighting, materials and viewpoints.

In **read-only mode**, deliver the plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify files or start renders.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Production and validation

1. For captured footage, preserve originals, synchronize lenses, calibrate distortion and match exposure and color. Stitch overlapping views per eye where applicable. Adjust moving masks and inspect ghosting, seams, zenith and nadir.
2. For synthetic production, model or import authorized assets, light and animate at consistent scale. Render a sample with a panoramic camera supporting the chosen projection. Use 2:1 for full monoscopic equirectangular 360° video. For stereo, check eye order, vertical disparity and depth comfort.
3. Stabilize the horizon and align points of interest across cuts. Apply the same rotation to the sound field. For Ambisonics verify target channel order and normalization. Separate head-locked narration from world sources and test localization while turning.
4. Export the 4K or 8K profile supported by source and destination. Record total and per-eye dimensions, frame rate and upscaling. Add projection, stereo and audio metadata as required and verify they survived encoding.
5. For YouTube 360°, verify spherical recognition after processing if upload is authorized. For Meta Quest, test the intended app and headset model. For WebXR, configure sphere or hemisphere texture mapping, per-eye cropping and user-initiated immersive session entry over HTTPS. Provide drag-to-look playback without a headset.
6. Play the final file on available targets. Inspect front, rear where applicable, poles, edges, subtitles, sync and dropped frames. Stop testing on discomfort, review motion and disparity and retest the corrected segment.

## Delivery

Deliver the spatial script, editable project, stitching or rendering settings, audio tracks, generated files and device matrix with evidence, failures and pending tests. If hardware is missing, document flat preview limitations and do not claim headset validation.

### Example

For a virtual tour, keep the camera still at the entrance. Use a fountain sound on the right to guide attention. When facing it, verify that the sound moves to the center and the image remains stable.

To reconstruct objects or environments from multiple views, use [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md).

To generate terrain, biomes and vegetation placement for the scene, use [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md).

To generate streets, blocks and buildings on terrain, use [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md).

To model and furnish interiors from floor plans and dimensions, use [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md).

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
