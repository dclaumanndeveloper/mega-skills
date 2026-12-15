---
name: procedural-city-and-urban-generation
description: "Use when generating procedural 3D cities, street networks, blocks, lots and modular buildings from a brief or OpenStreetMap. Use para gerar cidades e cenários urbanos 3D, bairros, ruas, quarteirões, lotes e fachadas procedurais a partir de descrições ou dados geográficos."
---

# Procedural city and urban environment generation

## Part 1 — Analysis and planning

1. Translate the brief or reference into a district plan. Record era, architectural style, uses, density, landmarks, heights, setbacks and facade variations. Define camera paths and viewing distances.
2. Identify extent, terrain, water, scale and local origin. For OpenStreetMap, record extract bounds, date, source, attribution and applicable ODbL obligations for the deliverable. Reproject coordinates to a local metric system and retain IDs and inverse transform. Separate observed data from artistic inference.
3. Map `district | street | width | sidewalk | block | lot | coverage | floors`. Plan intersections, bridges, tunnels and tile connections. Reserve plazas, trees and pedestrian paths before placing buildings.
4. Define stable seeds per district and lot, a licensed module library, memory, geometry and frame-time budgets. Select a pilot with a corner, elevation change and district transition. Define overlap, setback and continuity tolerances.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene or run generators.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender Geometry Nodes, use curves for streets and instances for modules. In Houdini, propagate street and lot attributes. In Unreal Engine PCG, filter points by masks and attributes. Expose parameters and preserve manual edits during regeneration.
2. Import or generate the street graph. Connect at-grade intersections and preserve grade separation for bridges and tunnels. Fit streets and sidewalks to terrain, checking ramps and edge continuity. Test routes between known points and review unexpected dangling ends.
3. Subtract rights of way, water and reserved areas. Extract closed blocks and subdivide into lots with street access. Apply setbacks and test actual polygons including courtyards and holes. Record infeasible lots. Preserve existing buildings where reliable geometry is available.
4. Generate houses, apartment buildings and towers by type. Prefer explicit height and document per-floor estimates. Face entrances toward streets, fit foundations to slopes and instance windows, facades, roofs and materials. Vary details while preserving district identity.
5. Space lights, benches and trees away from doors, crossings and traffic lanes. Prepare daylight and night lighting. Check shadows, emissive windows and readability along the intended route.
6. Use instancing, levels of detail (LOD) and regional streaming. Traverse boundaries and measure frame time and memory. Check collisions, floating objects, repetition and abrupt detail changes. Regenerate with the same seed and compare IDs and positions.

## Delivery

Deliver editable scene, street graph, lots, rules, seeds, assets, credits, previews and district results. Record assumptions and untested targets. If tools are missing, deliver the plan and identify pending outputs. Never present inferred geometry as a cadastral survey.

### Example

In Blender 4.3.2, run `scripts/city_pilot.py` from the text editor in an empty scene. The pilot creates a collection without saving files and checks 36 building volumes across nine blocks with 12 m streets and 3 m setbacks. It uses axis-aligned rectangles. Validate polygons for irregular lots.

To animate pedestrian and vehicle flows in the scene, use [crowd-and-traffic-simulation](../crowd-and-traffic-simulation/SKILL.md).

To model and furnish interiors from floor plans and dimensions, use [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md).

## Related skills

- [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
