---
name: architectural-visualization-and-interior-design
description: "Use when building 3D interiors from floor plans, dimensions or photographs, checking furniture layouts and rendering architectural walkthroughs. Use para visualização arquitetônica (ArchViz), design de interiores, modelagem de plantas baixas, distribuição de móveis e passeios virtuais."
---

# Architectural visualization and interior design

## Part 1 — Analysis and planning

1. Gather plans, photographs, dimensions, uses, occupants, visual budget and style. Record version, scale, north, units, levels, ceiling height and deliverables. Preserve originals.
2. Calibrate the plan using a known dimension and check another on a different axis. Compare diagonals, thicknesses, openings and heights against photographs. Distinguish measurements from assumptions. For text briefs propose adjustable dimensions. Record conflicts before modeling.
3. Map `room | activity | furniture | clearances | circulation | light | constraints`. Identify door, drawer and window sweeps. Plan routes between entrances and activity zones. Document supplied accessibility criteria and missing measurements.
4. Select references, materials, palette and decor variants. For daylight confirm orientation, location, time and obstructions or label lighting illustrative. Plan comparable views across variants.

In **read-only mode**, deliver analysis and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit the scene, run the pilot or start renders.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender or SketchUp, model floors, walls, doors, windows and stairs by level. For IFC check units, storeys, identifiers and openings before and after import. Record semantic losses during mesh conversion.
2. Generate furniture variants by zone and priority using real dimensions and recorded seeds. Exclude opening sweeps and test overlaps. Check continuous paths at the requested width with doors in use. For rotated furniture or irregular layouts, verify actual polygons and volumes.
3. Organize objects into reusable collections or components. Set up PBR materials with consistent texture scale, roughness, normals and reflections. Compare variants under fixed cameras and exposure.
4. Set up sun, sky and fixtures. Check shadows, reflections, light leaks and clipped windows in day and night views. In Unreal verify scale, materials, colliders and lighting after transfer.
5. Render presentation views and a top plan. For walkthroughs animate cameras and doors in 3D. Test turns, passage through openings, eye height, clipping planes and continuity. Play the export and check duration, resolution and motion.
6. Compare final dimensions against references and document deviations and conflicts per room. Distinguish visualization from construction documents and avoid compliance claims without appropriate assessment.

## Delivery

Deliver editable scene, furniture plan, variants, requested images or video, assumptions and checks. Identify untested formats and tools. If rendering is unavailable, list pending outputs.

### Example

Run `scripts/room_pilot.py` in the Blender 4.3.2 text editor and select ArchViz pilot. Play frames 1–25. The study uses a 5 × 4 m room, three furniture volumes, a 0.90 m path and a conservative rectangular door clearance. Dimensions are illustrative. The preview adds colors and a camera.

To author and validate reusable PBR materials and their maps, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

To turn shot intent into 3D camera paths, focus and controls, use [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md).

To plan 3D scene lighting and check continuity across shots, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Related skills

- [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
