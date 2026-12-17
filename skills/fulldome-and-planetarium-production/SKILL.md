---
name: fulldome-and-planetarium-production
description: "Use when producing fulldome films, planetarium shows, hemispherical Dome Master renders and astronomical simulations for domed theaters. Use para criar filmes Fulldome, sessões de planetário, projeções hemisféricas em cúpulas e simulações astronômicas com áudio espacial."
---

# Fulldome and planetarium production

## Part 1 — Analysis and planning

1. Obtain venue and playback server profiles. Record diameter, tilt, angular coverage, front orientation, seating, obstructions and speakers. Confirm projection, field of view, mask, exact dimensions, frame rate, color and accepted formats.
2. Plan each scene by duration, focus direction, movement, narration and sound cue. Check essential content from central, side and extreme rows. Allow viewers time to redirect their gaze.
3. For astronomy, document ephemeris source and version, observer location and altitude, instant, time scale, reference frame, units and refraction settings. Distinguish scientific simulation from illustration and disclose scale or speed changes.
4. Render representative frames at target resolution. Multiply frame count by average render time and bytes per frame to estimate compute and storage. Measure playback throughput and allow headroom for complex scenes and retries.

In **read-only mode**, preserve scenes, media and server settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Build a scaled 3D scene with the camera at the dome reference center. Animate paths with gradual acceleration and stable landmarks. Review rotations, flashes and peripheral motion in a hemispherical preview.
2. For an equidistant 180° Dome Master, inscribe a circle in a square frame. The dome axis maps to the center and directions 90° away map to the rim. For angle θ in degrees from the axis, use normalized radius θ/90. Follow the venue profile for other projections.
3. To convert panoramas, reconstruct each disk pixel’s direction and sample the spherical source at the corresponding orientation. Flag gaps without inventing coverage. Test an angular grid, front, left, right, center and rim. Apply tilt once in media or on the server.
4. Compare celestial positions at control times against an independent reference such as JPL Horizons under matching conditions. Record angular error and tolerance. Flag unverified results.
5. Align spatial audio front with picture front. Route channels or decode for the venue system. Verify speaker identification, sound paths, intelligibility and sync at the beginning, middle and end.
6. Export a 4K, 8K or higher master at approved dimensions. Keep projector-specific warping out of the master. Verify sequence order, missing frames, mask, color and sustained playback. Validate comfort and orientation from multiple seats or mark on-site checks pending.

## Delivery

Deliver the master, audio, channel map, technical manifest, scientific sources, preview and test results. Separate estimates, simulations and venue measurements. List unavailable files.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

In an equidistant 180° master, a marker 45° off axis should appear at half radius. If it does not, check lens projection before adjusting the scene.

## Related skills

- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [projection-mapping-and-immersive-visuals](../projection-mapping-and-immersive-visuals/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
