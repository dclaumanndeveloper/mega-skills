---
name: volumetric-fire-smoke-and-atmospherics
description: "Use when creating volumetric fire, smoke, fog, clouds, steam, dust or light shafts in 3D and validating OpenVDB caches. Use para simular fogo, fumaça, neblina, nuvens, vapor, poeira e iluminação volumétrica em cenas 3D com Mantaflow, Houdini Pyro ou Niagara."
---

# Volumetric fire, smoke and atmospheric effects in 3D

## Part 1 — Analysis and planning

1. Gather scene, camera, references, action, lighting, target and budget. Preserve originals. Confirm scale, axes, frame rate, duration, preroll and real-time requirements.
2. Choose homogeneous fog for uniform depth, procedural volumes for distant clouds or gas simulation for smoke, steam, dust and flames interacting with motion. Define where the character silhouette must remain legible.
3. Map `shot | domain | source | fields | wind | obstacles | light | acceptance criterion`. Plan density, simulated temperature, buoyancy, gravity, turbulence and dissipation for the scale and visual effect. Distinguish artistic settings from physical measurements.
4. Estimate grid dimensions from voxel size. For a dense grid, multiply voxel count by components and bytes per component. Account for additional buffers and measure memory, frame time and disk usage on a sample before extrapolating to sparse volumes.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene, run simulations or write caches.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender Mantaflow, configure a Gas domain, Flow sources and Effector obstacles. In Houdini Pyro, check input fields, voxel size and sparse domain bounds. In Unreal, verify Niagara Fluids support and select a 3D gas template compatible with the target.
2. Simulate at low resolution first. Adjust initial velocity, wind and buoyancy before adding turbulence and detail. Animate sources and colliders with characters. Inspect leaks, boundary clipping and instability during fast motion. Review margins and substeps before increasing resolution.
3. Connect density to absorption and scattering. For flames, inspect available fields and temperature range before mapping emission. Tune anisotropy, shadows and light shafts at fixed exposure. Check whether emission lights nearby objects in the selected engine and document auxiliary lights.
4. For clouds, combine broad shapes and fine detail while preserving scale. For steam and dust, match lifetime and dissipation to the action. Compare results with and without obstacles, including depth, contrast and occlusion near faces and hands.
5. Write versioned caches where supported. For OpenVDB, check density, temperature and velocity grid names, types, transforms, units and ranges. Preserve fields used by shading and motion blur. Test compression or precision reduction on a copy and compare before discarding detail.
6. Reopen the sequence on target and check start, middle, end and fast segments. Inspect missing frames, flicker, banding, noise, scale changes and lost detail. Compare time, memory and disk usage with the baseline. Invalidate caches affected by simulation changes.

## Delivery

Deliver editable scene, materials, settings, seeds, available caches, preview and per-shot measurements. Record versions, failures and pending checks. If the solver is unavailable, label procedural previews and identify unverified interactions.

### Example

In Blender Cycles, apply gray Principled Volume (linear RGB 0.2 per channel) to a cube without a surface shader against a white background with no direct lamp. Render EXR at densities 0, 0.3 and 1. Compare mean red channel values at the center with a fixed camera. Expect a progressive decrease in this scene. This measures material response without validating gas dynamics.

## Related skills

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
