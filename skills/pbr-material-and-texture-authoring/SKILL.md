---
name: pbr-material-and-texture-authoring
description: "Use when authoring reusable PBR materials, seamless textures and shader maps or fixing UV distortion and channel packing. Use para criar materiais PBR e texturas sem emendas, corrigir distorções UV, configurar mapas de superfície e organizar bibliotecas reutilizáveis para Blender, Substance 3D, Unreal Engine e Unity."
---

# PBR material and texture authoring

## Part 1 — Analysis and planning

1. Gather authorized references, photographs with scale, mesh, UVs, reference lighting and target. Identify substrate, coatings and wear. Distinguish measured properties from visual estimates. A single photo cannot establish exact depth or roughness.
2. Define light response by material. Inspect grain direction for wood and fabric, relief and pores for stone. Separate exposed metal from paint, oxide and plastic. For glass, check thickness, transmission and index of refraction against shader support.
3. Set physical repeat scale, texel density, camera distance and memory budget. Choose tiling textures, an atlas or UDIMs according to support. Plan wear on contact areas, edges and recesses based on actual use.
4. Record `map | source | resolution | precision | color space | channel | target`. Confirm engine version, metallic-roughness workflow, normal convention and displacement support. Use constants for spatially uniform properties.

In **read-only mode**, deliver diagnosis, map matrix and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit UVs, generate images or save materials.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Creation and validation

1. Work on a copy. Build a parameterized procedural graph or process photographs to correct perspective and baked lighting. If using AI, record model, settings and usage rights. Align all maps and share wear masks without copying identical contrast into every property.
2. Prepare Base Color (albedo for dielectrics) without baked shadows or highlights. Use sRGB for conventional color images and linear data for Roughness, Metallic, AO, Normal and Height. Keep ambient occlusion (AO) separate from color. Record displacement midpoint and physical amplitude. Prefer high precision for height.
3. Use a checker grid to detect stretching and uneven scale. Correct UV islands, orientation, unintended overlaps and padding. For tiling patterns, offset half the width and height with wrapping, repair seams and inspect all maps in a 3 × 3 grid.
4. In Blender, route tangent normals through a Normal Map node with non-color input. In Substance 3D, match the export preset to the target. Check green channel orientation before inverting. In Unreal, verify packed channel order. In Unity, check Smoothness placement in the selected shader and convert with `1 − Roughness` where applicable.
5. Compare the material on a plane, sphere and final mesh under neutral and grazing light. Rotate lighting to check inverted relief, fixed highlights and reflections. Test compression and mip levels at viewing distance. Measure target memory and reduce per-map resolution while preserving priority detail.
6. Organize the library by family, material and version. Include editable graph, maps, variants, scale, seeds, dependencies, licenses and import presets. Reimport into a clean project to detect broken paths, swapped channels and appearance differences.

## Delivery

Deliver requested materials, map manifest, target settings and validation results. Identify estimated values, unavailable tools and pending tests. Do not claim compatibility with untested engines.

### Example

For painted metal, use a chip mask to separate dielectric paint from exposed metal. If the target expects ORM, verify red for occlusion, green for roughness and blue for metallic. Inspect individual channels after import.

To plan 3D scene lighting and check continuity across shots, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

To consolidate assets into an editable scene and verify transfer between tools, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Related skills

- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
