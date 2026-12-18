---
name: editorial-corrections-and-retractions
description: "Use when coordinating post-publication corrections, errata and retractions across channels, tracking syndicated copies and verifying public notices. Use para coordenar erratas e retratações editoriais após publicação, rastrear republicações e verificar correções multicanal."
---

# Editorial corrections and retractions

Use to trace an error from the original publication through the last known copy. For a single print edition, follow the publication workflow.

To preserve browsable versions of web publications before or after changes, use [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md).

## Part 1 — Analysis and planning

1. Open a case with an ID, owner, date, original URL and disputed claim. Compare the published version with dated primary sources. Distinguish confirmed errors, unresolved disputes and later developments. Escalate uncertainty to the editor.
2. Map the original, translations, excerpts, newsletters, feeds and reposts by ID, URL, revision, owner and editability. Separate owned channels from partners and record coverage limits.
3. Rate severity by potential harm, reach, urgency and impact on the conclusion. Prioritize safety or privacy risks. Seek legal review where appropriate.
4. Recommend an update for later developments, a correction for a localized error and a retraction for an unsupported conclusion. Justify removal separately based on risk or obligation. Assign approvers and deadlines per channel.

In **read-only mode**, write only reports. Do not change publications, purge caches or contact partners. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Preserve the previous revision and decisions under restricted access subject to retention and privacy rules. Draft a dated notice explaining the change, reason, evidence and effect on the conclusion. Avoid repeating sensitive data.
2. Stage edits in private copies. Cross-link the notice and publication where safe. Mark retractions at the top of the content. For removal, retain a notice at the original URL where permitted.
3. Require explicit user authorization per action, revision and destination. Check the current revision before applying and pause that destination on concurrent edits. Log each action by case, channel and revision to prevent duplicates.
4. Update copy, headlines, metadata, previews and feeds while preserving stable identifiers. Purge affected caches. For immutable messages, prepare a separate correction. Request partner amendments only with authorization.
5. Check the signed-out public page, feed entry and each accessible copy. Compare against the approved revision and test links. Distinguish verified, pending third-party action, inaccessible and failed destinations. A sent request does not confirm correction.
6. Simulate stale caches, repeated runs, concurrent edits and partial failure in isolation. Reconcile uncertain responses before retrying. Escalate failures with deadlines and owners without automatically restoring the error.

## Delivery

Deliver the decision rationale, notice, copy map, history and per-destination evidence. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

A rate of 2% appeared as 20%. If the conclusion still holds, draft a correction. Record the corrected portal and keep the partner copy pending until the change is verified.

## Related skills

- [editorial-governance-and-release-management](../editorial-governance-and-release-management/SKILL.md)
- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md)
- [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
