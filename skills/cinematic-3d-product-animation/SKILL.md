---
name: cinematic-3d-product-animation
description: "Use when creating cinematic 3D product animations, 360-degree turntables, exploded views or animated product features for e-commerce and ads. Use para animação cinematográfica de produtos 3D, rotação de 360 graus, vista explodida, montagem e apresentação de funcionalidades para lojas virtuais e campanhas."
---

# Cinematic 3D product animation

## Part 1 — Analysis and planning

1. Identify product, variant, audience, goal, channels, runtime and deliverables. Gather multi-angle photos, dimensions, 3D or CAD model, specifications, label artwork and usage rights. Preserve originals.
2. Compare silhouette, proportions, colors and parts against references. Record confirmed dimensions, inferred surfaces and open questions. Link each feature to supplied evidence. Keep views external if the interior is unknown.
3. Consult the brand profile when available. Define art direction, palette, background, materials, lighting and brand placement. Choose views that reveal finishes without distorting the product or hiding mandatory information.
4. Build a storyboard with `shot | time | detail or feature | evidence | movement | camera | light | text`. Allow reading time, highlight one feature per shot and close on a stable product view. Plan framing for each aspect ratio.

In **read-only mode**, deliver diagnosis, storyboard and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit the scene, animate or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Creation and validation

1. Import the model into a working copy or model from available measurements and views. Check scale, normals, thickness and bevels. Separate moving parts, name components and set hierarchy, axes and pivots. Compare orthographic views with references.
2. Set PBR materials, texture scale and UV mapping. Apply approved artwork without recreating lettering. Use broad light sources, reflection cards and contact shadows. Check color, transparency and label readability under controlled exposure.
3. For a seamless turntable, fix the axis and use constant angular speed. For N frames, sample 360° × i/N for i from 0 to N−1. Check the last-to-first transition without duplicating the first pose. For detail shots, animate camera, focus and easing while retaining the focal point.
4. For exploded views, save rest transforms and separate groups along axes consistent with documented connections. Stagger movements to keep parts visible. On reassembly check positions, rotations and unintended intersections. Show features only within verified limits.
5. Review a moving preview and critical frames. Look for flicker, reflections obscuring details, distortion, mirrored labels and variant changes. Compare the reassembled product with the original and correct before final rendering.
6. Confirm current specifications for the requested store, YouTube, Reels or TikTok. Adapt camera, text and safe areas per target. Export only requested formats and check duration, resolution, color, pacing and readability on the target device. Never publish without authorization.

## Delivery

Deliver the storyboard, editable project with authorized dependencies, requested versions and per-channel validation record. Report approximations, missing resources and pending checks. If no renderer is available, identify what remains at the planning stage.

### Example

To check a four-second turntable at 30 fps, use 120 frames from 0° to 357° in 3° increments. Verify that the step back to 0° stays consistent and the logo remains readable in the front view.

To author and validate reusable PBR materials and their maps, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

To turn shot intent into 3D camera paths, focus and controls, use [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md).

To plan 3D scene lighting and check continuity across shots, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Related skills

- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
