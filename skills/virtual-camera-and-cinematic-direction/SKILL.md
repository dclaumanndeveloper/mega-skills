---
name: virtual-camera-and-cinematic-direction
description: "Use when directing virtual cameras in 3D scenes, animating camera rigs, dolly zoom, focus pulls and subject tracking or correcting occlusions. Use para direção cinematográfica de câmeras virtuais 3D, trajetórias, enquadramento, foco dinâmico e prevenção de colisões no Blender, Unreal Sequencer ou Unity Cinemachine."
---

# Virtual camera and cinematic direction

## Part 1 — Analysis and planning

1. Read the script, storyboard and reference edit. Identify what viewers should notice, the intended emotion and reveal timing. Confirm scene version, scale, axes, frame rate, delivery aspect ratios and target animation.
2. Map `shot | frames | subject | start and end framing | path | lens | focus | transition`. Mark the action axis, eyelines, lead room and text margins. Document intentional axis crossings between shots.
3. Choose position and distance for the intended perspective. Adjust sensor, focal length and crop to compose the image. Plan aperture, depth of field, focus target and motion blur. Check how each format changes the field of view.
4. Mark static and moving obstacles, transparent surfaces, intended occlusions and approach limits. Set tolerances for screen-space target drift, size variation, minimum clearance and duration of visibility loss.

In **read-only mode**, deliver the camera plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit the scene, create keyframes or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. Separate position, orientation, lens and focus controls. In Blender combine Follow Path, Track To and a focus object with verified axes. In Unreal Sequencer bind a Cine Camera Actor and Camera Cuts. In Unity check the Cinemachine version, tracking target, aim and Brain blends.
2. For pan and tilt, rotate around the camera pivot. For dolly, translate along the view axis. Use tracking to follow the subject, crane to raise or lower the camera and orbit to circle it. Shape acceleration and braking curves. For constant speed on curves, parameterize by distance traveled.
3. For a perspective dolly zoom with fixed sensor and crop, keep focal length divided by subject depth along the optical axis constant. Animate both together. Check projected size at intermediate frames and adjust if the subject changes pose.
4. Follow a stable character or object anchor with damping. Avoid orientation flips and horizon wobble. Animate focus pulls between targets separately from aim. Check sharpness and trailing during fast action and transitions.
5. Sweep the camera volume between positions and check near-plane corners. Test sightlines to multiple subject points. For unintended obstruction, adjust path or distance and ease back gradually. Preserve planned reveals and avoid crossing walls to reacquire the target.
6. Review every cut, path and aspect ratio at normal speed and frame by frame. Measure deviations against planned tolerances. Check spatial continuity, lens jumps, focus loss and collisions between keys. On export, bake constraints to curves where needed and compare the reimported camera with the original.

## Delivery

Deliver the shot plan, editable controls, curves, lens and focus settings and check results. List untested engines and unresolved deviations by frame range. If the scene or engine is unavailable, provide reproducible settings and instructions and identify unperformed work.

### Example

To preserve the apparent size of a flat front-facing target while moving from 6 m to 3 m, reduce focal length from 50 mm to 25 mm. At 4.5 m, check for 37.5 mm and compare target height in pixels.

To plan 3D scene lighting and check continuity across shots, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Related skills

- [animated-video-script-and-storyboard](../animated-video-script-and-storyboard/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
