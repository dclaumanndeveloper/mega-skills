---
name: cinematic-lighting-and-light-direction
description: "Use when designing cinematic lighting for 3D scenes, setting up three-point lighting, HDRI and global illumination or matching light across shots. Use para direção de luz cinematográfica em cenas 3D, iluminação de três pontos, luz indireta, sombras e continuidade luminosa entre planos no Blender, Unreal Engine e Unity."
---

# Cinematic lighting and light direction in 3D

## Part 1 — Analysis and planning

1. Read the script, references and camera sequence. Identify the focal point, emotion and what should remain hidden or readable. Inspect shadow direction, reflections, contrast and subject separation in the references.
2. Check scale, materials, subject positions and motion, time of day, windows and visible fixtures. Record engine, version, exposure, white balance, view transform and SDR or HDR target. Preserve a reference of the original setup.
3. Map `shot | motivating source | world direction | size | intensity and unit | color or temperature | contrast | transition`. Plan key, fill and rim lights according to scene needs. Mark intentional changes in time and atmosphere.
4. Choose comparable subject and background regions for continuity measurements. Set exposure, clipping, noise and frame-time tolerances for the target. Separate lighting adjustments from framing, material and grading changes.

In **read-only mode**, deliver the lighting map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit the scene, bake lightmaps or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a versioned copy. Lock exposure and white balance for comparisons. Group and name sources by role. Isolate the key, adjust apparent size for shadow softness and add fill and rim lights only where they improve readability.
2. For daylight exteriors, align sun, sky and HDRI orientation with the reference. Check licensing, color space and duplicate sun shadows. For interiors and night scenes, motivate artificial sources with windows, fixtures or signs. Shape reflections with area lights, bounce cards and flags.
3. In Blender, check World, lights and Cycles bounces or indirect lighting features in the installed Eevee version. In Unreal, verify support for Lumen or baked lighting. In Unity, identify the pipeline and configure compatible lights, probes and lightmaps. Rebuild static data after relevant changes.
4. Animate direction, intensity and color with editable curves for time-of-day transitions. Use dynamic lights for changes static maps cannot reproduce. Compare frames adjacent to cuts and preserve source positions in world space when cameras switch sides.
5. Inspect contact shadows, leaks, reflections, skin and materials in motion. Use histograms or false color to locate clipping. For comparable positive linear luminance values, calculate the change in stops as `log2(Y_final / Y_initial)`. Avoid pixel values already compressed by the display curve.
6. Compare consecutive frames on target for flicker, noise and automatic exposure changes. Tune one variable at a time, such as samples, shadow resolution or light range. Measure performance and revert changes that compromise intent or continuity.

## Delivery

Deliver the lighting map, editable settings, curves, engine parameters and per-shot checks. Record intentional deviations, limitations and pending tests. If the scene or engine is missing, provide the plan and identify unperformed adjustments.

### Example

For a conversation beside a window, keep the key anchored to the window across shot and reverse shot. If linear luminance on the same neutral surface changes from 0.18 to 0.36, investigate the one-stop increase before adjusting fill.

## Related skills

- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md)
- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
