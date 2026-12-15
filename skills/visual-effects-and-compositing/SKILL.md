---
name: visual-effects-and-compositing
description: "Use when compositing VFX into live footage, keying green screens, rotoscoping, tracking cameras or integrating 3D objects and set extensions. Use para criar efeitos visuais, fazer composição digital, chroma key, rotoscopia e rastreamento 2D ou 3D em filmagens reais."
---

# Visual effects and compositing

## Part 1 — Analysis and planning

1. Gather original footage, references, cleared assets, cut version and destination. Preserve sources. Confirm resolution, frame rate, frame range, edit handles, color space and alpha convention.
2. Inspect lens, distortion, horizon, perspective, parallax, depth of field, motion and occlusions. Record light direction and hardness, shadows, reflections, grain and motion blur. Request a scale reference or clean plate if essential.
3. Plan each shot as `ID | frames | effect | layers | matte | tracking | risk | acceptance criterion`. Use point tracking for position, planar tracking for rigid flat surfaces and a 3D camera solve for perspective changes with sufficient parallax.
4. Check local tools and resources. Consider Blender for 3D scenes, Fusion or After Effects for compositing, OpenCV for tracking and FFmpeg for tests and conversion. Estimate time, memory and storage from a sample of the hardest segment.

In **read-only mode**, deliver the plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the project or start renders.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Production and validation

1. Work on a copy with color management and linear-light compositing where appropriate. Undistort before tracking when needed. For green screens, sample the key color, combine core and edge mattes and suppress green spill. Rotoscope crossings and preserve hair, transparency and motion.
2. Separate camera and object motion. Exclude moving elements from the camera solve. Check independent points and reprojection error in pixels. Test a grid on the surface throughout the shot. If it slips, retrack or constrain the insert to the valid plane.
3. Position virtual objects and set extensions with consistent scale, perspective and occlusions. Match lighting, contact shadows and reflections. For rain, smoke or particles, tune gravity, wind, depth and scene interaction. Record simulation seeds and versions.
4. Composite layers respecting straight or premultiplied alpha. Match focus, exposure and blur. Restore lens distortion once if removed and match grain. Retain provenance for AI assets and label reconstructions in documentary contexts.
5. Inspect alpha against black and white. Review playback and inspect at 100% at extremes, occlusions and lighting changes. Look for halos, spill, edge chatter, floating objects and clipped shadows. Compare before and after and retest fixes.
6. Render to the editing format with alpha when requested. Reimport and check duration, numbering, transparency, color and shot continuity. Preserve editable layers and document limitations from missing tools.

## Delivery

Deliver finished shots, project, mattes, tracking data, settings, comparisons and per-shot checks. Distinguish previews from final files and list pending effects and tests.

### Example

With a blue background on input 0 and a red object against pure green on input 1, test the FFmpeg filter `[1:v]chromakey=0x00FF00:0.10:0.05[fg];[0:v][fg]overlay`. Check the blue background and red object throughout the clip. Recalibrate the key for each real shot's lighting.

To reconstruct objects or environments from multiple views, use [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md).

To simulate liquids, waves and water interaction with objects, use [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md).

To generate volumetric smoke, fire and atmospheric effects, use [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md).

To simulate solid object dynamics, joints and fracture, use [rigid-body-and-fracture-simulation](../rigid-body-and-fracture-simulation/SKILL.md).

## Related skills

- [professional-video-editing](../professional-video-editing/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [synthetic-media-provenance](../synthetic-media-provenance/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
