---
name: 3d-rendering-and-render-farm-optimization
description: "Use when optimizing 3D rendering with Blender Cycles, Eevee or Unreal Engine, benchmarking GPUs, distributing frames across a render farm or resuming failed jobs. Use para otimizar renderização 3D, medir custos e memória, distribuir quadros entre máquinas e retomar renderizações interrompidas."
---

# 3D rendering and render farm optimization

## Part 1 — Analysis and diagnosis

1. Identify scene version, engine, cameras, frame range, resolution, frame rate, passes, color management, deadline and budget. Record quality requirements and select light, typical and heavy shots including motion sequences.
2. Inventory CPU, RAM, GPU, VRAM, drivers, engine-visible devices, storage and network per machine. Check versions, plugins, licenses, fonts, textures and simulation caches. Mark unavailable data without presenting estimates as measurements.
3. Inspect existing logs. Separate loading, shader compilation, geometry build, ray tracing, denoising and writing. Relate memory peaks to textures, subdivision, instances, volumes and reflections. Define a reproducible baseline.
4. Compare local and cloud options. Estimate elapsed time by dividing frame count by measured aggregate throughput for equivalent scenes and adding setup and transfers. Sum billed hours per machine at applicable rates, storage and traffic. State assumptions, currency and failure allowance. Require authorization for spending and external transfers.

In **read-only mode**, deliver findings and a test plan as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not change settings, launch renders or provision resources.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. On a versioned copy, automate compatible device selection and verify the actual pilot device in logs. In Cycles, compare available CPU and GPU devices on the same scene. In Eevee, evaluate shadows, sampling and reflections. In Unreal Movie Render Queue, test warm-up, spatial and temporal samples.
2. Measure the baseline and vary one setting at a time. Test adaptive sampling, bounce limits and denoising where supported. Adjust textures and subdivision by screen coverage. Compare time, RAM and VRAM at identical resolution and color settings. Revert changes that introduce flicker, smearing or detail loss.
3. Pin versions, seeds, assets and caches in a manifest keyed by scene, settings, shot, frame, pass and output. Validate a common frame on each machine type. Distribute independent frames in batches proportional to throughput. Preserve order for uncached simulations and include warm-up for temporal effects.
4. Claim each task with a renewable lease. Write images to unique temporary files. Before publishing, verify lease ownership and validate full decode, dimensions, channels, passes and version. Publish atomically without overwriting another worker's valid result. Assemble video after checking the entire sequence.
5. Monitor unique validated frames over total, recent throughput, remaining time, memory, errors and accrued cost. On restart, reconcile the manifest with files. Requeue only missing, invalid or incompatible outputs without active leases. Bound retries with backoff. Isolate recurring failures and pause at the budget limit.
6. Compare consecutive segments against the baseline at normal speed and 100% scale. Check worker transitions, noise, motion, transparency and color. Verify order, duration and missing frames. Document rollback and keep versions separate.

## Delivery

Deliver reproducible settings, manifest, verified outputs and a comparison of frame time, memory, quality and cost. Separate projections from measurements and list pending machines, engines and checks. If only one machine is available, validate local recovery and mark distribution as untested.

### Example

In a temporary three-frame PNG sequence, keep frame 1 valid, truncate a copy for frame 2 and leave frame 3 missing. Recovery should render only 2 and 3. Verify that frame 1 remained untouched and a subsequent run schedules no work.

To simulate liquids, waves and water interaction with objects, use [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md).

To generate volumetric smoke, fire and atmospheric effects, use [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md).

To simulate solid object dynamics, joints and fracture, use [rigid-body-and-fracture-simulation](../rigid-body-and-fracture-simulation/SKILL.md).

To consolidate assets into an editable scene and verify transfer between tools, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Related skills

- [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
