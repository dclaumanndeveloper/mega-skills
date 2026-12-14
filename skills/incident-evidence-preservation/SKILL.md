---
name: incident-evidence-preservation
description: "Use when collecting, verifying, or retaining authorized digital evidence during a security incident (e.g. we were hacked, preserve logs and disk images, chain of custody, forensic evidence). Use para coletar, preservar e verificar evidências digitais em incidentes de segurança (p. ex.: fomos invadidos, preservar logs e imagens de disco, cadeia de custódia, evidência forense)."
---

# Digital evidence preservation during incidents

## Part 1 — Review and diagnosis

1. Identify the case, authorized scope, sources, and owners. Include relevant logs, configurations, access records, and snapshots. Prioritize sources that can expire or change during containment and recovery. Coordinate collection with incident response.
2. Record the time range, source time zone, clock reliability, and coverage limits. Choose the least intrusive supported method and note changes collection may cause. Identify retention, storage, and privacy requirements.
3. Define who may collect, hold, analyze, and share each item. Agree on integrity and chain-of-custody criteria and how to record missing, incomplete, or corrupted items.

In **read-only mode**, deliver the matrix `Source | Time range | Loss risk | Owner | Proposed action`. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Use the approved export or snapshot mechanism. Record each item's ID, source, time range, collection time in UTC, collector, tool, and version. Document gaps, errors, and any source-side transformations.
2. Compute a cryptographic digest such as SHA-256 over the collected bytes at the first opportunity. Record it in a protected manifest and verify it when copying, transferring, or recovering items. Store the original with restricted access, encryption, and tamper protection according to policy.
3. Analyze verified copies. Link each derivative to its original and record filtering, normalization, redaction, or other changes. Preserve original timestamps and document timeline conversions. Share only authorized content with authorized recipients.
4. For each transfer, record the item, previous and new custodian, timestamp, purpose, and integrity verification result. Keep access records. Apply retention, hold disposal when preservation is required, and dispose of items only under authorized policy.
5. Rehearse with fictitious logs and synthetic files. Simulate an unavailable source, interrupted transfer, and digest mismatch. Isolate unverified copies and record their status. Have another owner recover a copy, verify custody, and trace a conclusion to its source with limitations documented.

## Deliverables

Deliver the inventory, integrity manifest, custody log, item references, and test evidence. Distinguish confirmed facts, gaps, and collection limits.

See `../incident-response/SKILL.md` for containment and recovery and `../security-audit-logging/SKILL.md` for event generation. In a partial installation, use the project's approved preservation procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

During an unauthorized access incident, prioritize volatile evidence, copy relevant logs to protected storage, and record their hashes and collector. Coordinate collection before containment steps that would alter those records.
