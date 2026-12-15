---
name: 3d-scene-assembly-and-interoperability
description: "Use when assembling 3D scenes from multiple assets, managing OpenUSD layers and variants, relinking dependencies or transferring scenes across tools via FBX, Alembic, GLB or glTF. Use para montar cenas 3D, corrigir referências, gerenciar camadas e variantes OpenUSD e validar a interoperabilidade entre Blender, Maya, Houdini, Unreal Engine e Unity."
---

# 3D scene assembly and interoperability

## Part 1 — Analysis and planning

1. Identify the master scene, each agent's contributions, source and target tools, versions and installed plugins. Define what must remain editable and what may be baked to samples or textures. Preserve originals.
2. Inventory models, instances, skeletons, animations, cameras, lights, materials, textures and caches as `ID | owner | version | path | hash | dependencies | license | status`. Traverse nested references and record cycles, missing files, name collisions and incompatible versions.
3. Compare units, up axis, forward direction, handedness, origin, pivots, frame rate, range, time codes and color management. Record a known dimension, world transforms and reference frames for target comparison.
4. Build a feature matrix per importer covering native support, conversion, loss or pending checks. Prefer OpenUSD for layered composition, FBX for compatible skeletons and clips, Alembic for sampled geometry and glTF or GLB for real-time delivery. Confirm extensions and limitations in the actual versions.

In **read-only mode**, deliver the inventory, matrix and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit references, import assets into the project or export scenes.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. On a versioned copy, automate assembly from the manifest. Load dependencies before consumers. Use stable IDs and per-asset namespaces. On reruns update only changed versions. Stop on ownership conflicts and keep local overrides in separate layers.
2. In OpenUSD, maintain a root layer, discipline sublayers and references for reusable assets. Use payloads for on-demand loading and variant sets for alternatives. Check strength ordering, prim paths, selections and overrides. Preserve editable composition before creating flattened copies.
3. Resolve paths relative to the declaring layer or file. Check case, sequences, UDIM tiles and external files, even for GLB. Relink by ID and hash or confirmed mapping. Log old and new paths. Never replace ambiguous files by name alone.
4. Apply unit and axis conversions once. Verify scale, normals, hierarchy and root motion. Bake constraints to curves or procedural materials to maps only on delivery copies when necessary. Record dropped features and retain the native project.
5. Export per target and reopen in a clean project without access to original folders. Check references, instances, variants and object counts by type. Compare dimensions, poses, duration, framing, lighting and materials at first, middle, last and state-change frames.
6. Compare images from the same camera with equivalent exposure and color transform. Investigate differences beyond agreed tolerances. Repeat assembly to detect duplicates and test restoring the previous version. Mark targets without an available importer as pending.

## Delivery

Deliver the editable master scene, authorized target packages, version manifest, conversion settings, reassembly instructions and a report of losses and checks. Distinguish completed exports from verified imports.

### Example

When assembling a Maya character, Blender set and Houdini cache, isolate contributions by layer. Replace only the set and check that character scale, timing and ground contact remain intact without duplicating geometry.

## Related skills

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
