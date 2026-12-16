---
name: 2d-background-and-multiplane-animation
description: "Use when painting layered 2D backgrounds, animating multiplane parallax, looping scenery or creating independent environmental motion. Use para criar cenários 2D em camadas, animação multiplano com paralaxe 2.5D, fundos contínuos e movimento próprio de árvores, nuvens e água."
---

# 2D backgrounds and multiplane animation

## Part 1 — Analysis and planning

1. Read the script, storyboard and authorized references. Record style, palette, time of day, light direction, duration, frame rate and output formats. Identify the main action and areas that must remain readable.
2. Draw the horizon, vanishing points, ground plane and character scale. Mark paths, contacts and moments when scenery passes in front of or behind the character.
3. Map `layer | depth | scale reference | displacement | local motion | cycle duration | mask`. Separate foreground, action plane, background and sky. Identify where wind, currents or another stimulus changes the scene.
4. Project framing bounds onto each layer along the camera path. Allow extra artwork beyond the edges for translation, rotation and alternate formats. Identify hidden areas to draw as camera position changes.

In **read-only mode**, deliver the layer map, motion plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit files, draw or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Creation and validation

1. Work on a versioned copy. Illustrate separate layers with shared registration and transparency. Complete previously hidden areas and inspect edges against light and dark backgrounds. Preserve perspective and adjust contrast and detail with distance.
2. In Blender Grease Pencil or After Effects, position planes in depth and match scale through the starting camera. In Toon Boom Harmony, organize planes with transform controls. In OpenToonz, position columns and camera in the Stage Schematic. Check installed version capabilities.
3. In perspective, translate the camera laterally for parallax and verify that nearby elements travel more pixels than distant ones. In orthographic projection, animate relative offsets per layer. Avoid applying the same compensation twice.
4. Animate local action with drawings or articulated controls. Anchor roots and vary branch bending. Let clouds evolve with the wind and draw ripples, foam and reflections following the current. For day-to-night transitions, coordinate sky, shadows, lights and character palette.
5. For scrolling backgrounds, match tile edges and repeat copies beyond the frame. Close the loop with displacement equal to a whole number of tile widths and matching local phases. Avoid duplicating the end frame. Store tiles and cycles separately for reuse.
6. Lock the camera and disable simulated parallax to check independent motion. Then freeze local action and traverse the path to inspect gaps, seams and occlusions. Restore all motion and check foot contacts, contact shadows and character readability across two cycles. If only the camera moves, label the output a camera study.

## Delivery

Deliver editable layered files, per-shot depth layout, cycles, camera settings, requested outputs and check results. Record limitations and pending tests. Without a compatible editor, provide the plan and identify outstanding elements.

### Example

For a riverside walk, keep the bank on the foot-contact plane and let nearby vegetation cross the screen faster than the hills. With the camera stopped, check that leaves still sway and foam follows the water.

## Related skills

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [2d-character-rigging-and-cutout-animation](../2d-character-rigging-and-cutout-animation/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
