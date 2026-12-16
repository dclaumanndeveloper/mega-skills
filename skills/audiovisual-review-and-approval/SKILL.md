---
name: audiovisual-review-and-approval
description: "Use when coordinating collaborative video reviews, reconciling timecoded feedback across cuts, tracking revisions and recording explicit client sign-off. Use para consolidar comentários por cena e código de tempo, acompanhar correções entre versões e registrar aprovação explícita do corte audiovisual."
---

# Collaborative audiovisual review and approval

## Part 1 — Analysis and planning

1. Identify the reference cut by immutable version ID or hash. Record duration, frame rate, starting timecode and drop-frame or non-drop-frame convention. Confirm who comments, who resolves conflicts and whose approvals each deliverable requires.
2. Import Frame.io comments through authorized access or read supplied CSV, JSON and notes. Preserve messages, replies and authorship. Track each request as `ID | version | scene | in–out | author | change | priority | owner | status | evidence`.
3. Map review video positions to the timeline accounting for extra slates and start offsets. Check reference frames near both ends. Leave general notes untimed and flag ambiguous references for confirmation.
4. Group duplicates while retaining original IDs. Classify blockers, required fixes and suggestions. For incompatible requests, document options and impact, route the decision to its owner and proceed with independent items. Define a verifiable criterion per change.

In **read-only mode**, write only reports. Do not edit projects, create markers, reply to comments or change approvals. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Duplicate the sequence and label the round. Create markers in Premiere Pro or DaVinci Resolve through available integrations, using version and comment ID to prevent duplicates. Without integration, deliver a CSV table of times, IDs and instructions and flag import as pending.
2. Apply only authorized changes with professional-video-editing. Preserve the previous cut and record decision, owner and old and new times. After cuts or speed changes, remap notes using scenes and reference frames. Do not automatically transfer notes from removed scenes.
3. Export an identified version and compare equivalent excerpts side by side, aligning the action. Check audio, subtitles and adjacent transitions. Match each request to its criterion and record evidence in the new cut. Distinguish applied, verified, pending and rejected with reasons.
4. Prepare a preview with changes and open decisions. Share or update Frame.io only with authorization and access restricted to intended recipients. Without access, deliver the preview locally and mark sharing pending.
5. Record approval only with explicit decisions from required approvers, date, scope, evidence and exact version ID. Silence and resolved comments do not establish acceptance. Keep blockers open until corrected or explicitly waived with evidence. A new version needs a new decision. Treat publication as a separate action.

## Delivery

Deliver the feedback matrix, decision history and requested markers and revised cut. Generate the technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, versions, evidence, severity, actions and limits. Verify both files and report generation failures.

### Example

A client requests a title correction at 42 seconds in version 2. Version 3 removed three seconds from the opening. Check the title at 39 seconds, record both times and keep version 3 approval pending until confirmed.

## Related skills

- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
