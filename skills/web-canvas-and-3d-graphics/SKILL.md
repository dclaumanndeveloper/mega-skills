---
name: web-canvas-and-3d-graphics
description: "Use when building or reviewing 2D and 3D graphics in the browser with Canvas, WebGL, WebGPU, or libraries such as Three.js, including render loop, performance, memory, fallbacks, and accessibility (e.g. 3D scene lagging on phones, WebGL or Three.js rendering, canvas animation, GPU fallback). Use para construir ou revisar gráficos 2D e 3D no navegador com Canvas, WebGL, WebGPU ou bibliotecas como Three.js: loop de renderização, desempenho, memória, alternativas e acessibilidade (p. ex.: cena 3D travando no celular, renderização WebGL ou Three.js, animação em canvas, alternativa sem GPU)."
---

# 2D and 3D web graphics with Canvas, WebGL, and WebGPU

This skill covers **interactive rendering in the browser**. See [game-development](../game-development/SKILL.md) for full games using engines, [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) for charts and dashboards, [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) for native code compiled for the web, and [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for general page metrics.

## Part 1 — Reading and assessment

1. Define the goal, such as a product viewer, map, editor, simulation, or background effect. Identify the lowest-spec supported device and target frame rate. Choose Canvas 2D for simple drawing or WebGL or WebGPU for many objects or 3D. Prefer a mature library where possible.
2. Review the render loop. Check use of `requestAnimationFrame`, pausing when the tab is hidden, timing based on elapsed time, and redraws triggered by changes in static scenes.
3. Review per-frame costs, including draw calls, repeated geometry and materials without instancing, allocations in the loop, texture sizes, shadows, post-processing, and canvas resolution on high-density screens.
4. Review resource and memory handling, including explicit disposal of GPU geometry, textures, and buffers, graphics context loss and restoration, progressive model loading, and compressed texture and mesh formats.
5. Review mouse, touch, and keyboard input, reduced-motion preferences, text alternatives for canvas content, fallbacks when GPU support is unavailable, and browser compatibility.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Measure CPU and GPU time per frame, draw calls, and memory with browser profilers and library tools. Fix the bottleneck shown by the measurements.
2. Reduce work with instancing for repeated objects, merged static geometry, levels of detail, camera culling, and resolution and frame-rate limits on lower-end devices.
3. Release resources when components unmount and handle context loss with a recoverable error state. Keep the graphics loop independent of the UI framework's render cycle.
4. Provide descriptions and equivalent controls outside the canvas, keyboard focus, support for `prefers-reduced-motion`, and sufficient contrast for text over the scene. Provide a static fallback without GPU support.
5. Test on physical entry-level devices, with the tab in the background, resizing, orientation changes, context loss, and maximum scene size. Compare frame rates and memory before and after.

## Deliverables

Deliver the technology choice and rationale, changes, before-and-after measurements by device, resource and context handling, accessibility fallback, and compatibility limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a 3D product viewer stutters on entry-level phones, measure frame times, reduce texture sizes and draw calls through instancing, cap resolution on dense screens, dispose of resources when leaving the page, and offer a static image where rendering is unsupported.

## Related skills

- [game-development](../game-development/SKILL.md) for full games and engine workflows.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) for data charts and dashboards.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) for compute-intensive work outside JavaScript.

In a partial installation, apply the equivalent minimum checks and record any pending work.
