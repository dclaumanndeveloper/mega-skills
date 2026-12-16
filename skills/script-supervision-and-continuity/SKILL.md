---
name: script-supervision-and-continuity
description: "Use when supervising script continuity across out-of-order shoots, logging slates and takes, matching action and flagging missing coverage for editors. Use para atuar como continuísta, registrar claquetes e tomadas, conferir a continuidade narrativa e visual entre cenas e apontar lacunas de cobertura para a montagem."
---

# Script supervision and cinematic continuity

For verified card offloads, editorial proxies and review dailies, use [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the approved script and revisions, shot list, call sheets, camera and sound reports and available references. Preserve scene IDs. Separate shooting order, edit order and story chronology, accounting for flashbacks, time jumps and parallel threads.
2. For each scene, record story day and time, location, characters, what each knows and required lines and actions. Match the incoming state to the previous outgoing state within the same narrative thread. Mark intentional changes and the revision supporting them.
3. Prepare entry and exit sheets for wardrobe, makeup, hair, props, set and light. Record position, hand used, movement direction, axis and eyeline. Select references keyed by scene and take to restore the correct state on another shooting day.
4. Map each line and action to planned shots. Identify moments needed on both sides of a cut and those a reaction or insert can cover. Without footage, limit analysis to script and planning gaps.

In **read-only mode**, preserve sources and production records. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Logging and validation

1. Generate an XLSX workbook with chronology, takes, coverage and open issues. Link `shoot day | scene | shot | slate | take | camera | picture file | audio | in and out | fps | revision`. For animation or AI video, use render ID and version when no slate exists.
2. Check the log against files and spoken dialogue. Record improvisations, omissions, action changes and director notes with source and date. Preserve earlier versions. Mark missing information unknown and distinguish director preference from technical assessment.
3. Locate matching frames by gesture or line and record each reference file and time. Use FFmpeg to extract frames and OpenCV to align comparable regions using fixed landmarks when available. Compare object outlines and displacement and inspect adjacent frames in motion.
4. Treat automated differences as leads. Check perspective, occlusion, mirroring, lighting and narrative intent before confirming a mismatch. Record uncertainty when angles prevent comparison. Without vision tools, compare manually where possible and list pending checks.
5. Cross-check required actions against usable takes. Distinguish undelivered footage from confirmed missing coverage. For each gap, identify an alternate take, insert or minimal pickup with the line, gesture, framing and state to restore.
6. Reopen the workbook and check duplicate IDs, links, ranges and picture and sound references. After new takes or revisions, reassess dependent scenes and close issues only with evidence. Pass options to editorial without changing originals.

## Delivery

Deliver continuity sheets, XLSX and the technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, scene coverage, evidence, severity, actions and limits. Check readability and reconcile totals across formats. Report generation failures.

### Example

In the wide shot, the character sets a cup down before the last word. In the close-up, she still holds it at the end of the line. Check the gesture in another take and tell editorial which segment preserves the action.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audiovisual-production-planning-and-budgeting](../audiovisual-production-planning-and-budgeting/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
