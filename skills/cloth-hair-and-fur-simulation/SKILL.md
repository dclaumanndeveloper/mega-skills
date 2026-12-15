---
name: cloth-hair-and-fur-simulation
description: "Use when simulating cloth, hair and fur on animated 3D characters, grooming strands, fixing garment collisions or baking dynamics caches. Use para simulação física de roupas, cabelos e pelos em personagens 3D, criação de mechas, correção de atravessamentos e gravação de caches."
---

# Cloth, hair and fur simulation

## Part 1 — Analysis and planning

1. Gather character, approved animation, wardrobe, motion references, camera and target. Preserve originals. Confirm units, scale, gravity, frame rate, starting pose, range and preroll.
2. Classify each fabric by mass per area, elasticity, bending and shear resistance, damping, friction and thickness. For hair and fur, map growth direction, length, density, clumping, curl and root-to-tip stiffness. Label estimated values.
3. Map `garment or region | attachment | contact surfaces | critical motion | tolerance | test`. Include garment layers, shoulders, neck, hands, accessories and environment. Identify initial intersections and abrupt animation changes.
4. Choose baked or real-time simulation. Check features in the installed Blender, Houdini or Unreal Engine version. Estimate time per frame, memory and cache storage on a segment with a fast turn, contact and rest.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene, run simulations or write caches.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. On a versioned copy, prepare an evenly sampled simulation mesh and simplified colliders following the body. Check normals, scale and clearance. Bind the render mesh to the simulation mesh and verify that skeletal deformation is applied only once.
2. Configure seams, pin weights and free regions. Tune drape and folds under gravity before enabling wind and body motion. Enable layer collisions and self-collision where needed. Adjust margins to scale to avoid both penetration and floating fabric.
3. Create guide curves attached to the deforming surface. Groom by region and vary length, clumping and stiffness. Simulate guides and interpolate render strands. Inspect roots, tips and interpolated strands near the face and collar.
4. Play through preroll and the critical segment. For tunneling, check colliders and increase substeps. For excessive stretch, check constraints and iterations. Change one parameter at a time and compare penetration depth, root drift, stretch and cost per frame.
5. In Blender, check Cloth, Collision and the available guide dynamics method. In Houdini, check Vellum constraints and disk caching. In Unreal, validate Chaos Cloth, Groom and skeletal mesh binding. Test on target and reduce guides or resolution per level of detail while preserving silhouette.
6. Bake the cache with scene version, topology, animation, parameters, seeds, frame rate and range. Invalidate affected caches after changes. Reopen the scene, compare playback against the preview and inspect cuts, missing frames, jitter and contacts at normal speed and frame by frame.

## Delivery

Deliver editable scene, guides, pin maps, applicable caches, preview and measurements per segment. Record tools, versions, parameters, limitations and pending checks. If the solver is unavailable, provide the setup plan and identify missing outputs.

### Example

In Blender 4.3.2, drop a horizontal 1 m grid with 11 × 11 vertices from 0.5 m above a 4 m floor at Z = 0. Use Cloth with quality 6 and Collision on the floor. Record minimum evaluated vertex world Z for frames 1 through 48 at 24 fps. Verify that the grid falls and stays above the floor. Repeat with cloth collision disabled in a fresh scene to confirm the test detects passage through the floor.

To benchmark 3D rendering costs, distribute frames or resume interrupted batches, use [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md).

## Related skills

- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
