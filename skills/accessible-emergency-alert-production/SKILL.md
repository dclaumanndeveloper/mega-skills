---
name: accessible-emergency-alert-production
description: "Use when preparing accessible multilingual public warnings, validating Common Alerting Protocol (CAP) messages or testing emergency alert updates and cancellations across channels. Use para produzir alertas de emergência acessíveis e multilíngues, validar mensagens CAP e ensaiar atualizações e cancelamentos em múltiplos canais."
---

# Accessible emergency alert production

## Part 1 — Analysis and planning

1. Identify the issuing authority, jurisdiction, approver and applicable CAP profile. Verify the current official bulletin through an authenticated channel. Record source, version, date, time and time zone. If sources conflict, retain draft status and escalate to the responsible person.
2. Extract hazard, urgency, severity, certainty, area, audience, validity and protective action. Preserve official classification distinctions. Never invent routes, shelters, deadlines or instructions. Flag missing data and block release of unconfirmed critical content.
3. Map `audience | language | access need | channel | limit | fallback | owner`. Plan SMS, apps, displays and compatible systems. Provide alternatives independent of internet access, sight or hearing. Check character limits, coverage and availability.
4. Separate environments, credentials and destinations. Use fictional data and mock receivers without production access. Label all test versions as tests, including audio and images. Do not use real recipient lists.

In **read-only mode**, preserve settings and messages. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Use plain language to state who should act, where, when and how, identifying the hazard and source. Keep essential actions available without links. Check translations, negations, dates, units and place names with fluent reviewers.
2. Prepare accessible text, authorized voice audio, pictograms paired with text and relevant sign language video, including Libras for Brazilian audiences where appropriate, reviewed by qualified professionals and fluent Deaf signers. Verify equivalence to the official version and record pending formats. Avoid flashes and color-only instructions.
3. Generate XML following [CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html) and the local profile. Set a unique identifier, sender, timestamp with offset, status, message type and scope. Use `status=Test` for technical tests. For multilingual alerts, separate `info` blocks by language and verify urgency, severity, certainty, validity and area. Validate the schema, local rules and agreement between geographic descriptions and coordinates.
4. Implement adapters in isolation. Check SMS segmentation, notification truncation, display reading time and screen reader announcements. Test primary channel failure and compare received content against approved copy. Distinguish provider acceptance from confirmed delivery.
5. For `Update` and `Cancel`, issue a new identifier and list affected messages in `references` using `sender,identifier,sent` triples. Simulate duplicates, delays, out-of-order delivery and expiry. Block stale retries, refresh persistent channels and prepare explicit corrections for delivered messages. Expiration does not establish an all-clear.
6. Require explicit human approval by the responsible authority before any real dispatch, including updates and cancellations. Bind approval to the exact version, area, destinations, channels and validity period. Invalidate approval after changes. Test approval never authorizes production.

## Delivery

Deliver drafts by language and channel, CAP XML, coverage matrix, test results, pending items and approval record without secrets or unnecessary personal data. Identify simulated results.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

If a delayed alert copy arrives after cancellation, verify in the simulator that the display stays current and the queue does not generate another SMS.

## Related skills

- [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md)
- [transactional-notifications-and-delivery](../transactional-notifications-and-delivery/SKILL.md)
- [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md)
- [sign-language-video-production](../sign-language-video-production/SKILL.md)
- [augmentative-and-alternative-communication](../augmentative-and-alternative-communication/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
