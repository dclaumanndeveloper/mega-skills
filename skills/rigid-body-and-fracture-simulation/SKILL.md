---
name: rigid-body-and-fracture-simulation
description: "Use when simulating rigid bodies, collisions, stacking, articulated props or procedural fracture in 3D animation. Use para simular corpos rígidos, quedas, empilhamento, articulações e fragmentação de objetos virtuais no Blender Bullet, Houdini RBD ou Unreal Chaos."
---

# Rigid body collisions and fracture in 3D

## Part 1 — Analysis and planning

1. Gather scene, references, camera, animation, target and budget. Preserve originals. Confirm scale, units, gravity, frame rate and range. Mark expected falls, rotations, contacts, breaks and settling on the timeline.
2. Map `object | material | volume | mass | center of mass | friction | restitution | collider`. For closed homogeneous solids, estimate mass as density × volume in consistent units. For hollow pieces, count only material volume. Record artistic approximations.
3. Classify static, animated and dynamic bodies. Inspect normals, scale, origins, concavities and initial overlaps. Diagram connections between parts, identifying pivots, axes, motion limits and breakable joints.
4. Set penetration, drift and settling tolerances according to scale and framing. Plan a pilot covering the fastest contact and tallest stack. Estimate frame time, memory and cache size based on active bodies, fragments and constraints.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene, fracture meshes, run simulations or write caches.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender Bullet, configure Rigid Body World and active or passive bodies. In Houdini, use stable piece names, constraints and RBD Bullet Solver. In Unreal Chaos, check Geometry Collections, clustering and break events. Verify installed version support.
2. Prefer primitive or convex colliders. For moving concavities, combine convex shapes. Fit margins to thickness and verify the animation-to-physics handoff without position or velocity jumps. Test falling, bounce, rotation and stacking before adding detail.
3. Generate procedural fragments on a copy with a recorded seed. For virtual glass, vary radial cells around the contact. For wood, elongate splinters along the grain. For ceramics, use irregular pieces. Close interior faces, preserve materials and check that fragment masses sum to the original mass.
4. Cluster fragments and connect neighbors with breakable joints. For mechanisms, align hinge or slider pivots and axes. Test limits and compare against a control joint under the same animation. Avoid redundant constraints and conflicting collisions between connected parts.
5. For tunneling, review thickness, substeps and continuous detection where available. For unstable stacks, examine masses, margins and solver iterations. Change one parameter at a time. Measure penetration, drift, break timing and cost before and after.
6. Simplify distant colliders and allow settled pieces to sleep. Bake a versioned cache with geometry, parameters, seeds and range. Invalidate results after relevant changes. Compare positions and rotations during cache playback, including contacts and cuts.

## Delivery

Deliver editable scene, colliders, pieces, joint map, available cache, preview and measurements. Record versions, limitations and pending tests. If the engine is unavailable, deliver the plan and identify unperformed simulations. Limit conclusions to virtual animation.

### Example

In Blender 4.3.2, drop two active 1 m cubes centered at Z = 2 and 3.5 m over a passive floor at Z = 0. Use box colliders, zero restitution, 24 fps, 20 substeps and 20 iterations. Simulate 120 frames. During the last 24, check centers at 0.5 and 1.5 m within 1 cm. Compare heights with cache playback.

## Related skills

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
