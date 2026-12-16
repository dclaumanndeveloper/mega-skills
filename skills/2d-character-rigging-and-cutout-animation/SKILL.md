---
name: 2d-character-rigging-and-cutout-animation
description: "Use when rigging layered 2D characters for cutout animation, setting pivots, mesh weights and deformers or building reusable motion libraries. Use para articular personagens 2D por recortes, separar ilustrações em camadas e configurar esqueletos, deformadores e ciclos reutilizáveis no Live2D, Spine, Moho ou Toon Boom Harmony."
---

# 2D character rigging and cutout animation

## Part 1 — Analysis and planning

1. Gather authorized artwork, character sheet, views, script and desired motions. Confirm resolution, scale, frame rate, target and editor version. Preserve original art and identify missing or merged parts.
2. Inspect proportions, silhouette, asymmetry and joint range. Mark pivot centers at shoulders, elbows, hips and knees. Plan overlaps to cover joints and alternate drawings for turns that expose hidden parts.
3. Map `part ID | layer | parent | pivot | draw order | control type | limits`. Separate torso, limbs, hands, eyes, brows, mouths, hair locks and accessories as needed. Distinguish rigid pieces, deformable meshes and drawing swaps.
4. Define neutral pose, expressions, contacts, cycles and transitions. Reserve channels for speech and blinks. Check which controls and deformations survive the target format. Record alternatives for unsupported features.

In **read-only mode**, deliver the parts map, control plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not cut artwork, edit the project or record animations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. On a versioned copy, separate pieces while preserving shared origin and registration. Complete hidden areas required by poses. Overlay the reconstructed neutral pose on the original and check edges, transparency, alignment and draw order.
2. Choose the installed tool's workflow. In Live2D Cubism, bind ArtMeshes to rotation and warp deformers and set parameters. In Spine, organize bones, slots and attachments. In Moho, configure bone layers and Smart Bones. In Harmony, use pegs, deformers and drawing substitutions.
3. Build the hierarchy from the root and test each pivot independently. Where supported, use forward kinematics (FK) for free gestures and inverse kinematics (IK) for contacts. Match poses when switching controls. Avoid applying parent transforms twice.
4. Concentrate vertices around bends. For weighted meshes, normalize influences and limit them to neighboring parts. Test extreme poses and intermediate combinations. Correct gaps, volume loss and flips with mesh edits, corrective poses or alternate drawings.
5. Animate expressions, hands and depth changes through parameters and drawing swaps. Add lag and damping to hair, clothing and accessories while anchoring roots. Check that secondary motion preserves facial and gesture readability.
6. Version poses and clips in a library with control IDs, duration, start and end poses and dependencies. Reuse a clip in another shot. Check loop seams, contacts, masks, draw order and neutral reset. Reopen the export on target and compare against the editable animation.

## Delivery

Deliver layered artwork, editable rig, control map, motion library and per-target checks. Report limitations and pending tests. Without a compatible editor, deliver the assembly plan and identify assets still to be created.

### Example

For a reusable wave, pivot the arm at the shoulder, bend the elbow and delay the wrist. When the hand crosses the face, check draw order. Apply the wave in another shot and verify that the existing facial expression is preserved.

To build layered backgrounds with parallax and independent environmental motion, use [2d-background-and-multiplane-animation](../2d-background-and-multiplane-animation/SKILL.md).

## Related skills

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
