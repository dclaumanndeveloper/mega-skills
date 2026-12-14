---
name: data-loss-prevention
description: "Use when preventing sensitive data leakage through exports, downloads, or outbound sharing with content-based policies. Use para prevenir vazamento de dados em exportações, downloads e compartilhamentos conforme o conteúdo e o destino."
---

# Data loss prevention in exports and sharing

## Part 1 — Reading and diagnosis

1. Inventory data classes, owners, authorized destinations and exit channels. Include downloads, scheduled reports, attachments, links and integrations. Map where the content is generated, temporarily stored and delivered.
2. Define with the owners the matrix `class | channel | recipient | purpose | decision`. Specify when to allow, mask, alert or block. Record rule precedence, the handling of unclassified data and the limits of authorized exceptions.
3. Identify formats that can be inspected, size limits and points where classification may be unavailable. Define the behavior when the result is uncertain and the acceptable criteria for coverage, latency and false positives.

In **read-only mode**, deliver the matrix and the test plan. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Apply the policy before delivering the artifact or issuing the link. For asynchronous jobs, preserve the identity, scope and destination of the original request. Revalidate the policy and authorization before publishing and at access when the channel supports that control.
2. Keep temporary artifacts and partial outputs in restricted storage until the decision. Inspect the exact version to be released, validate the masked output and block restricted data when a mandatory check fails. Define expiry, revocation and cleanup compatible with the channel.
3. Version rules and exceptions with owner, scope, reason and validity. Record class, channel, decision and policy version without writing sensitive values into logs, notifications or failure queues.
4. Test with entirely synthetic data. Cover internal, sensitive and similar benign content, permitted and denied destinations, masking, large or multiple files and unsupported formats. Simulate classifier failure, partial generation, job repetition and revocation while the export is queued. Confirm that only the approved output reaches the test destination.
5. Measure coverage, false positives and negatives and latency on labeled examples. Rehearse in staging and use observation without relaxing existing controls when rules need tuning. Enable in stages and validate that rollback keeps pending artifacts restricted.

## Delivery

Deliver versioned policies, enforcement points, test evidence and procedures for exceptions, expiry and rollback. Report channels or formats with pending coverage.

See `../analytics-data-access-governance/SKILL.md` for analytical authorization and `../bulk-data-import-and-export/SKILL.md` for file processing.

## Related skills

- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) for the privacy impact assessment of new data uses.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For report exports, classify columns with national ID numbers and email as restricted, allow a full export only for the finance profile, mask for the others, block sending to external recipients and measure false positives for two weeks in alert mode before blocking.

In a partial installation, use the project's equivalent flows.
