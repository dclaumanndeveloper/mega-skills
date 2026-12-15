---
name: character-keyframe-animation
description: "Use when creating original 3D character keyframe animation, pose-to-pose acting, walk and run cycles, jumps or FK/IK transitions from a script. Use para animar personagens 3D por quadros-chave, criar atuação corporal, ciclos de caminhada e corrida, saltos e transições entre cinemática direta e inversa."
---

# 3D character keyframe animation

## Part 1 — Analysis and planning

1. Read the script, storyboard and dialogue. Identify goals and shifts in intent. Translate emotions into posture, gaze, gestures and pauses. Plan original poses even without recorded reference.
2. Confirm scale, frame rate, duration, camera and joint limits. Map controls for root, pelvis, spine, hands, feet and FK/IK switches. Choose root motion or an in-place cycle. Reserve facial channels already animated.
3. Record `frames | intention | key pose | breakdown | support | center of mass | control | acceptance criterion`. Mark contacts, impulses and recovery. Check balance over the support base in static poses.
4. Apply the 12 principles according to style. Plan staging, appeal and solid posing. Choose straight-ahead or pose-to-pose animation. Define anticipation, timing, slow in and slow out, arcs, squash and stretch, exaggeration, secondary action and follow-through with overlapping action.

In **read-only mode**, deliver the pose map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the rig, set keys or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a versioned copy. In Blender, separate actions and adjust curves in the Graph Editor. In Maya, use animation layers and the Graph Editor. In Unreal, bind Control Rig to the character in Sequencer. Check installed version capabilities.
2. Block key poses with stepped interpolation. Start with root, pelvis and torso. Check line of action, silhouette and intent through the final camera. Add breakdowns to establish trajectory and spacing before smoothing curves.
3. Use FK for free swings and IK for planted contacts on the floor or props. Before switching, match poses in world space, align the knee or elbow pole control and key the controls and switch. Check adjacent frames for pops.
4. For walks, mark contact, down, passing and up poses. Include flight in runs. Separate preparation, takeoff, flight, landing and recovery in jumps. Lock supports only during contact. For in-place cycles, simulate forward travel when checking sliding.
5. Refine curves and arcs. Stagger starts and stops of shoulders, arms and hands according to the action. Preserve impacts and expressive pauses. Correct flips, stiffness, intersections and unmotivated simultaneous motion.
6. Review at normal speed and frame by frame from front, side and final camera. Measure contact drift relative to the supporting surface. Play three consecutive loops and check pose, velocity and accumulated root displacement at the seam. Exclude the duplicate end pose from loop playback.

## Delivery

Deliver the pose map, editable actions, clip ranges, root motion convention and checks per segment. Record limitations and pending tests. Without a compatible rig, deliver the key plan and identify what remains unanimated.

### Example

For a character hesitating before sitting down, hold the gaze, shift the pelvis back and lean the torso forward to balance weight. Check that feet stay planted until seat contact and that the torso settles after the pelvis.

## Related skills

- [animated-video-script-and-storyboard](../animated-video-script-and-storyboard/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
