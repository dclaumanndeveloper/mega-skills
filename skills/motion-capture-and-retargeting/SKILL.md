---
name: motion-capture-and-retargeting
description: "Use when extracting markerless motion capture from video, rigging 3D characters, retargeting mocap between skeletons or fixing foot sliding with inverse kinematics. Use para captura de movimento corporal, facial e das mãos por vídeo, rigging, transferência de animação entre esqueletos e correção de pés deslizantes com cinemática inversa."
---

# Motion capture and retargeting

## Part 1 — Analysis and planning

1. Identify footage, performer, character, action, segments and target. Verify permission to capture and reuse the performance, including face and hands. Preserve originals and restrict access to pose data. Confirm permission before sending material to third parties.
2. Inspect frame cadence, timestamps, camera, lighting, blur, mirroring and occlusions. Mark planted contacts, jumps, prop interactions and joints outside the frame. Plan a neutral pose and extra hand and face views when needed.
3. Compare hierarchy, A or T rest pose, local axes, handedness, units, proportions, facial controls and joint limits. Map `source bone | target | axis correction | limit | control | gap`. Decide between root motion and an in-place cycle.
4. Choose a video pose estimator and available tools. Record single-camera depth ambiguities. For multiple views, calibrate and synchronize before triangulation. Define contact and timing tolerances for a pilot segment.

In **read-only mode**, deliver diagnosis, map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the rig or generate animations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Extract markerless body, face and hand landmarks according to visibility and permissions. Record confidence and time per landmark. Separate camera and body motion. Interpolate only short gaps without cuts or contact changes. Flag uncertain segments for manual adjustment or recapture.
2. On a copy in Blender or equivalent, build or adjust the skeleton, position pivots, bind the mesh and normalize weights. Test shoulders, hips, knees and fingers at extreme poses. Fix deformation before retargeting.
3. Align reference poses. Convert rest-relative rotations into target local axes respecting hierarchy. Preserve target bone lengths and scale root displacement by the target-to-source leg length ratio. Map expressions to facial controls calibrated on a neutral pose.
4. Smooth noise while retaining impacts. During contacts, pin feet or hands with inverse kinematics (IK) in floor or prop space. Guide knees and elbows, adjust pelvis for unreachable targets and blend constraints in and out. Release feet during jumps.
5. Compare footage and animation from front and side. Measure maximum contact deviation from the anchor per interval. Check penetration, joint flips, expression timing and loop continuity. Correct and repeat tests after baking constraints to keyframes.
6. Export FBX or glTF according to importer support and BVH for hierarchy and motion without mesh or facial morph targets. Reimport into a clean scene. In Unity check Avatar and Root Motion. In Unreal Engine check IK Rig, IK Retargeter and root. Test duration, axes, scale, contacts and preserved channels in the requested target.

## Delivery

Deliver editable rig, bone map, clips, comparison preview, settings and contact measurements. Identify inferred channels, incomplete formats and untested targets. If tools or material are unavailable, record pending work without claiming missing exports.

### Example

In a 31-frame 2D test with the foot pinned at the origin, move the hip from −15 to +15 cm at a height of 90 cm. Transfer from a 50 + 50 cm leg to a 48 + 32 cm leg, scaling the trajectory by 0.8. Compare foot distance from the origin when copying angles and solving target IK.

To animate character mouths and expressions from speech, use [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md).

To simulate clothing, hair and fur on the animated character, use [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md).

To animate pedestrian and vehicle flows in the scene, use [crowd-and-traffic-simulation](../crowd-and-traffic-simulation/SKILL.md).

To consolidate assets into an editable scene and verify transfer between tools, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

To create original keyframed body acting from a script, use [character-keyframe-animation](../character-keyframe-animation/SKILL.md).

## Related skills

- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
