---
name: traditional-2d-frame-by-frame-animation
description: "Use when drawing traditional 2D frame-by-frame animation, timing exposure sheets, creating inbetweens, cleaning line art or coloring cels. Use para animação tradicional 2D quadro a quadro, folhas de exposição, desenhos intermediários, limpeza de traços e colorização."
---

# Traditional 2D frame-by-frame animation

To animate physical objects and assemble stop motion photo sequences, use [stop-motion-animation-production](../stop-motion-animation-production/SKILL.md).

## Part 1 — Analysis and planning

1. Read the script, storyboard, animatic and available dialogue. Identify the intent of each action, contacts and expression changes. Confirm resolution, aspect ratio, frame rate, duration and starting frame for each shot.
2. Define visual style using authorized references. Gather character views, proportions, palette, line weight and deformation limits. Mark anatomical landmarks and asymmetric features to check turns and perspective changes.
3. Plan an exposure sheet per shot with `layer | drawing ID | start | inclusive end | duration | action | sound`. Record holds and intentional blanks. Distinguish video frame rate from the number of frames each drawing remains visible.
4. Mark key poses, extremes, anticipation and breakdowns defining motion arcs. Choose exposures of one, two or more frames according to speed and readability. Separate background, body, face, props and effects when their timing differs.

In **read-only mode**, deliver the proposed sheet and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not edit the project, draw or render.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Creation and validation

1. Work on a versioned copy. In Blender Grease Pencil or Krita, organize layers and drawing frames on the timeline. In OpenToonz or Toon Boom Harmony, assign drawings to exposure sheet cells. Check installed version capabilities.
2. Rough in key poses. Check silhouette, balance, volume and support before adding details. Play the pencil test with audio at delivery speed and adjust holds before filling gaps.
3. Use onion skinning to draw breakdowns and inbetweens. Vary spacing with acceleration and weight. Reconstruct anatomy through turns, follow hand and foot arcs and redraw parts emerging from occlusion.
4. Clean up lines on a separate layer. Flip adjacent drawings to catch unintended jitter, inconsistent line weight and drifting proportions. Preserve intentional line boil. Pin contact points during planted poses and check layer order.
5. Apply the approved palette using color IDs. Close fill gaps, check transparent edges over light and dark backgrounds and look for unpainted areas. Review shadows and details in motion.
6. Check total exposures and blanks per layer against the shot interval. Investigate missing drawings, accidental repeats and jumps at loop seams. Reopen requested outputs and check cadence, sync, dimensions and transparency where applicable.

## Delivery

Deliver the editable project, final exposure sheet, palette, requested outputs and per-shot checks. Identify rough work and pending tasks. If drawing tools are unavailable, deliver the plan and list outstanding frames.

### Example

For a 24-frame shot at 24 fps, expose four drawings for two frames each, eight drawings for one frame each during the fast gesture and a final drawing for eight frames. Verify 13 drawings in one second and a final hold on frames 17 through 24.

To rig layered artwork and reuse motion across shots, use [2d-character-rigging-and-cutout-animation](../2d-character-rigging-and-cutout-animation/SKILL.md).

To build layered backgrounds with parallax and independent environmental motion, use [2d-background-and-multiplane-animation](../2d-background-and-multiplane-animation/SKILL.md).

## Related skills

- [animated-video-script-and-storyboard](../animated-video-script-and-storyboard/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [character-keyframe-animation](../character-keyframe-animation/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
