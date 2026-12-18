---
name: editorial-governance-and-release-management
description: "Use when coordinating editorial approval workflows, enforcing publication embargoes and scheduling multichannel content releases across time zones. Use para governança editorial, aprovação de versões, controle de embargos e publicação coordenada em múltiplos canais e fusos horários."
---

# Editorial governance and release management

To track corrections and retractions across channels after publication, use [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md).

## Part 1 — Analysis and planning

1. Inventory assets, attachments, translations, revisions, channels, accounts, audiences and calendar entries. Identify collisions and dependencies between releases.
2. Compare effective permissions with the author, reviewer, approver and operator matrix. Define authority levels, delegates and mandatory legal reviews per territory.
3. Record the embargo source, start, expiry, release window and IANA time zone per destination. Resolve ambiguous or nonexistent local times with the owner before converting to UTC.
4. Check previews, direct URLs, caches, feeds and integrations for early exposure. Document cancellation capabilities and rollback limits.

In **read-only mode**, write only reports. Do not schedule, publish or change permissions. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Implement per-destination transitions from draft through review, approval and scheduling to publication. Enforce roles server-side and log decisions with actor, UTC time, reason and full revision hash.
2. Require all approvals and explicit user authorization for the revision, account, channel and window before automating dispatch. On edits or revocation, invalidate clearance, cancel queued jobs and external schedules, verify cancellation and escalate uncertainty.
3. Restrict previews and attachments. Withhold public feeds and cache entries. Use an internal queue if the platform cannot revalidate before publication.
4. At dispatch, recheck revision, authorizations, permissions, clock and window. Automatically release only once both embargo expiry and scheduled time have been reached within the window. Block on missing evidence.
5. Reserve a unique key per release, revision and destination. Query the provider after uncertain responses before retrying. Bound retries, alert on partial failures and preserve successful deliveries.
6. Confirm visibility and remote IDs. Log events without secrets. For authorized rollback, withdraw where supported, purge caches and report irretrievable copies or messages.
7. In isolation, simulate daylight saving transitions, the instant before and at release, revocation, changed revisions, duplicate dispatch and partial failures. Verify no early exposure and one delivery per authorized destination.

## Delivery

Deliver the approval matrix, local and UTC calendar, revision history, channel states, tests and rollback plan. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, use this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If revision 3 was approved for the portal and the newsletter changed to revision 4, hold the newsletter until fresh approval and authorization.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [social-content-publishing](../social-content-publishing/SKILL.md)
- [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md)
- [press-relations-and-media-kit-production](../press-relations-and-media-kit-production/SKILL.md)
- [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
