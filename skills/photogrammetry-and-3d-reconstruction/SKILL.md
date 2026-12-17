---
name: photogrammetry-and-3d-reconstruction
description: "Use when reconstructing 3D models from photos or video with photogrammetry, NeRF or Gaussian Splatting, validating scale or optimizing scanned meshes. Use para reconstrução 3D de objetos e ambientes a partir de fotos ou vídeos, fotogrametria, validação de escala e otimização de malhas digitalizadas."
---

# Photogrammetry and 3D reconstruction

For a 3D product turntable, assembly sequence or exploded view, use [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md).

To project animations onto physical surfaces and calibrate projectors, use [projection-mapping-and-immersive-visuals](../projection-mapping-and-immersive-visuals/SKILL.md).

## Part 1 — Analysis and planning

1. Define subject, end use, dimensional tolerance, required views, formats, polygon budget, memory and hardware. Preserve originals and calibration. Confirm permissions before sending captures to third parties and protect faces and locations.
2. Assess sharpness, exposure, focal length, motion, overlap and parallax. For video, select sharp frames with actual camera translation. Discard duplicates and reserve independent views for validation.
3. Plan overlapping orbits at different heights with diffuse light, stable focus and exposure. Include a scale reference and a separate check distance. Mask the stationary background for turntables. Flag reflections, transparency, textureless areas and occlusions requiring additional shots.
4. For editable meshes or measurement, prefer multi-view photogrammetry. For novel view synthesis, consider NeRF or Gaussian Splatting according to GPU and viewer support. These representations do not guarantee metric geometry. With one photo, label AI-generated hidden surfaces as estimates.

In **read-only mode**, deliver a coverage map, capture plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify sources or start reconstruction or training.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Reconstruction and validation

1. On copies, calibrate lenses, match features across views and estimate poses with structure from motion (SfM). Triangulate and jointly refine cameras and points. Inspect registered views, disconnected components and reprojection error in pixels. Recapture missing coverage before densification.
2. Orient axes and set scale using a known distance. Compare an independent measurement with its reference and record absolute and relative error. Declare relative scale without reliable metric references. Low reprojection error alone cannot establish dimensional accuracy.
3. For photogrammetry, estimate multi-view depth, fuse maps into a dense point cloud and mesh it. Remove outliers, correct normals and intersections and document hole filling. Preserve the detailed master and distinguish observed from inferred surfaces.
4. For NeRF or Gaussian Splatting, train on aligned images and poses. Save settings and checkpoints. Inspect held-out views and intermediate paths for floaters and flicker. Deliver the representation and a compatible viewer. Validate any extracted mesh separately.
5. For meshes, retopologize, unwrap UVs and project textures. Reduce baked shadows in albedo. Bake normals from the master and label estimated roughness and metallic values. Generate levels of detail (LOD) and compare silhouettes, seams, PBR materials and runtime performance on target.
6. Export GLB, glTF, OBJ, FBX or USDZ as supported. Include external textures and record material losses. Reimport in a clean environment and check units, axes, scale, normals and appearance against held-out views. Reject metric delivery if errors exceed the agreed tolerance.

## Delivery

Deliver permitted sources, camera map, model, optimized versions, reproducible settings and a report of coverage, measurements and tests. If tools, GPU or captures are missing, identify pending outputs and the next required shot or step.

### Example

For a rectified stereo pair with parallel cameras and aligned principal points, compute `Z = f × B / d`. With focal length 800 px, baseline 0.20 m and disparity 80 px, depth is 2 m. Reject zero disparity and check projection in a third view.

To author and validate reusable PBR materials and their maps, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

To consolidate assets into an editable scene and verify transfer between tools, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Related skills

- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
