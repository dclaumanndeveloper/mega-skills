---
name: fluid-and-water-simulation
description: "Use when simulating liquids, ocean waves, waterfalls, foam and splashes in 3D with Blender Mantaflow, Houdini FLIP or Unreal Niagara. Use para simulação de líquidos, ondas, rios, piscinas, cachoeiras, espuma e respingos em cenas 3D com interação entre água, personagens e objetos."
---

# Fluid simulation and water effects in 3D

## Part 1 — Analysis and planning

1. Gather scene, camera, references, animation, target and budget. Preserve originals. Confirm units, scale, gravity, frame rate, duration, preroll and real-time requirements.
2. Record density, viscosity, surface tension and reference temperature where relevant. Distinguish dynamic from kinematic viscosity and check engine units and controls. Document approximations when the tool cannot represent a physical property.
3. Prefer spectral waves for distant open seas. Consider height fields for shallow rivers and nonbreaking pool ripples. Choose a local volumetric domain for waterfalls, dives and large displacements. Plan the transition between distant surfaces and near-field simulation.
4. Map `segment | domain | initial volume | sources and sinks | colliders | event | acceptance criterion`. Identify thin walls, fast motion and open boundaries. Estimate memory, time and cache storage with a pilot segment. Doubling resolution on all three axes of a uniform grid multiplies cell count by eight.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene, run simulations or write caches.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender, use Ocean for surface waves or Mantaflow with a Liquid domain, Flow sources and Effector colliders. In Houdini FLIP, configure particle separation and collision volumes. In Unreal, select a supported Niagara Fluids template and check GPU and frame-time budgets.
2. Set initial volume, flow rate, emission velocity and drainage. Align preroll with body animation. Verify closed geometry, obstacle thickness relative to cell size and animated collider velocity. Distinguish liquid displacement by an object from buoyancy forces applied to the object.
3. Simulate at low resolution before refining. Inspect leaks, tunneling, instability and volume loss. Compare initial and final volume in closed tanks. Account for cumulative inflow and outflow in open systems. Review margins, resolution and substeps for fast motion, changing one parameter per test.
4. Generate foam at crests and impacts, submerged bubbles and plausible spray trajectories. Tune emission and lifetime to scale. Reconstruct and smooth the mesh while preserving thin sheets. Check seams, temporal continuity and character contact.
5. Set transmission, reflection, refraction and absorption according to medium and depth. For clear water in air, start with a refractive index near 1.33. Check normals, transparency, submerged objects and appearance at grazing angles.
6. Version parameters, seeds, topology, animation and range. Bake data before dependent meshes and particles where supported. Invalidate affected results after changes. Reopen caches, compare control frames and measure time, memory and storage. Reduce distant detail after checking silhouette.

## Delivery

Deliver editable scene, settings, applicable caches, preview, measurements and limitations. Identify tested interactions and engines. If a solver fails, record the stage, error and pending results. A wave preview does not validate volumetric collisions.

### Example

In Blender 4.3.2, configure Ocean in Generate mode with viewport resolution 8, spatial size 50, wind velocity 12 and seed 7. Compare vertex heights at times 1, 2 and 1 again. Check for motion between times and repeatability of the initial state.

To generate terrain, biomes and vegetation placement for the scene, use [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md).

## Related skills

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
