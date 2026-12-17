---
name: projection-mapping-and-immersive-visuals
description: "Use when designing projection mapping for facades, objects or immersive rooms, simulating projector coverage, warping surfaces and blending multiple projectors. Use para criar video mapping, projeção mapeada e ambientes imersivos, calcular cobertura, corrigir geometria e calibrar sobreposições entre projetores."
---

# Projection mapping and immersive visuals

For hemispherical Dome Master production for planetariums, use [fulldome-and-planetarium-production](../fulldome-and-planetarium-production/SKILL.md).

## Part 1 — Analysis and planning

1. Gather plans, photos, dimensions, materials, ambient light, viewing positions, duration, projectors, lenses, video outputs and software versions. Map obstructions, audience paths and projection exclusion zones.
2. Reconstruct the surface to scale from a mesh, survey or photogrammetry. Verify an independent dimension. Assign IDs to faces, corners and control points. Record uncertainty and preserve the original geometry.
3. For each projector, estimate throw ratio as lens distance divided by image width at the reference plane. Map each projector’s active pixels onto a common surface mesh. Compute coverage as the union of footprints. For each projector and local surface axis, estimate pixels per meter from mapped grid spacing. Report unique spans per axis and local densities separately in shared regions. Count shared coverage once, without adding pixel densities. Report a single raster size only for a defined output grid.
4. Estimate average illuminance in lux by dividing usable luminous flux in lumens by illuminated area in m². Document losses and assumptions. Plan to measure uniformity and contrast under actual lighting. Agree on alignment, latency and playback tolerances with the crew.
5. Structure the narrative by surface and scene. Record `ID | region | action | cue | duration | output | fallback`. Define the intended viewpoint for perspective illusions and check what other audience members will see.

In **read-only mode**, preserve projects and equipment. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Position virtual cameras matching the projectors. Simulate numbered grids, shadows, gaps and intersections. Create masked 2D animations and 3D sequences aligned to surface relief. Preview from several audience positions before installation.
2. Configure the available tool. In TouchDesigner, match mesh points to calibration points in CamSchnappr. In Resolume Arena, route slices in Advanced Output. In MadMapper, map surfaces to outputs. Record where each correction occurs to avoid applying it twice.
3. At the authorized venue, isolate each output, adjust focus and optical position and align the grid to physical landmarks. Use corner pinning for planes and mesh warping for irregular shapes. Measure residual error at independent points and mask excluded areas.
4. Match color and brightness, blend overlapping edges and check black levels with dark, gray and white patterns. Recheck in motion under show lighting. Save a profile per projector.
5. Synchronize music and lighting through timecode or cues. Map sensors to bounded actions with trigger cooldowns. Test clock or sensor loss, fallback scenes and manual recovery. Do not activate physical outputs without authorization.
6. Export files per output at native resolution with a frame rate and codec supported by the media server. Reopen the project, play a full cycle and measure seam alignment, drift, dropped frames and latency. Compare with tolerances and record pending on-site tests.

## Delivery

Deliver the model, coverage map, calculations, preview, editable project, media, masks, profiles and operation and recovery instructions. Distinguish estimates, simulations and field measurements. List unavailable artifacts.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

If a line doubles at the seam between two projectors, realign their isolated grids before adjusting overlap brightness.

## Related skills

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [multicamera-concert-and-show-production](../multicamera-concert-and-show-production/SKILL.md)
- [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
