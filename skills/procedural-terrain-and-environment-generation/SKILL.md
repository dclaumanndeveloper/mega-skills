---
name: procedural-terrain-and-environment-generation
description: "Use when generating procedural 3D landscapes, heightmaps, erosion, biomes and vegetation scattering in Blender Geometry Nodes, Houdini or Unreal Engine PCG. Use para gerar terrenos e ambientes naturais 3D, mapas de altura, erosão, biomas e distribuição procedural de vegetação e rochas."
---

# Procedural terrain and natural environment generation

## Part 1 — Analysis and planning

1. Translate the brief into a landscape plan with climate, season, biomes, mountains, valleys, forests or deserts. Identify camera paths, navigable areas, sightlines and features that must remain visible.
2. Define extent, units, origin, water level, elevation and sample spacing. For geographic data, record source, license, projection, vertical datum and gaps. Distinguish invented landforms from measured elevations.
3. Map `biome | elevation | slope | moisture | substrate | species | density | exclusions`. Reserve riverbeds, paths, buildings and buffers. Plan gradual biome transitions and select licensed assets.
4. Estimate vertices, instances, memory, draw calls and frame time on the target platform. Choose a pilot section with water, slopes and a tile boundary. Record independent seeds for terrain, erosion and vegetation.

In **read-only mode**, deliver a plan, acceptance criteria and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene or generate maps or instances.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender, combine mesh displacement with Geometry Nodes. In Houdini, use HeightField and its masks. In Unreal, import terrain into Landscape and sample its surface in PCG. Expose seeds, scale, amplitudes and densities for editing.
2. Build broad forms first, then layer finer noise. Use world coordinates along tile boundaries. Preserve the original map and apply visual thermal or hydraulic erosion on a separate layer. Use overlapping margins during erosion and check heights and normals at seams.
3. Derive slope, drainage direction and flow accumulation. Trace rivers from concentrated flow, carve channels and check continuity to lakes or outlets. Correct unexplained uphill sections. Pass riverbeds and masks to water simulation.
4. Blend rock, soil, sand and ground cover materials by slope, altitude and moisture. Adjust texture scale, normals and roughness. Check repetition and stretching on cliffs under final lighting and planned atmospheric conditions.
5. Scatter trees, shrubs, grass and stones using masks and minimum spacing. Vary scale and orientation within species limits. Project roots onto the ground and check for floating objects, overlap and intrusion into excluded areas. Animate wind with fixed roots and per-instance phase variation.
6. Reuse geometry through instancing and set levels of detail (LOD) and distance culling. Traverse the scene to detect popping, gaps and silhouette loss. Measure target performance. Repeat with identical seeds and compare heights and positions. Change one seed at a time and check dependencies.

## Delivery

Deliver editable scene, graph or script, heightmaps and masks, asset catalog, seeds, versions, previews and measurements. Document tile regeneration and list limitations, untested formats and engines. Without a 3D tool, deliver the plan and identify pending outputs.

### Example

In Blender 4.3.2, generate a 64 × 64 m terrain with 65 × 65 vertices. In Geometry Nodes, distribute points on faces with slope up to 25° and all vertices above 0.10 m. Run twice with seed 7 and compare heights and sorted positions. Repeat with seed 8 and verify variation while respecting the mask.

To generate streets, blocks and buildings on terrain, use [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md).

To author and validate reusable PBR materials and their maps, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

## Related skills

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
