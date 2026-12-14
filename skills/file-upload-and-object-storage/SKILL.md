---
name: file-upload-and-object-storage
description: "Use when designing or implementing backend uploads, presigned direct uploads, or authorized object downloads. Use ao planejar, implementar ou revisar upload de arquivos e armazenamento de objetos."
---

# File uploads and object storage

## Part 1 — Reading and planning

1. Review upload and download flows, account and permission models, storage, and provider limits. Identify allowed types, sizes, quotas, retention, and resumability requirements.
2. Choose backend-mediated or direct uploads by flow. Define create and read permissions, file states, and handling for incomplete, rejected, and deleted uploads.
3. Plan content, integrity, and size validation, plus quarantine and malware scanning where required. Set acceptance criteria for interruption, concurrency, link expiry, and orphan cleanup.
4. Deliver the inventory, gaps, and prioritized plan. Stop after the report for audits.

## Part 2 — Implementation and testing

1. Keep objects private by default. Authorize uploads by account and resource, generate keys server-side, and store the original name as sanitized metadata. Record file states for database and storage reconciliation.
2. Stream backend uploads with size and time limits. Inspect content type where applicable and stop on failure. Confirm durability before marking receipt.
3. For direct uploads, issue a short-lived signed URL or policy restricted to the method and key of an authorized session. Apply provider limits where supported. Verify size, integrity, and session binding on finalization. Support multipart or resumption when needed and close abandoned sessions.
4. Block downloads while validation is pending. Finalize only the validated version or promote it to a key the client cannot overwrite. Make finalization idempotent and reconcile storage and database failures.
5. Recheck permission before signed download URLs or backend delivery. Use short-lived links and attachment disposition when appropriate. Document retention, deletion, and incomplete-session cleanup.
6. Test in-scope flows for invalid and oversized files, interruption and resumption, expiry, duplicate finalization, tenant isolation, and attempted downloads before validation. Deliver changes and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Issue an expiring signed image upload URL with supported type and size limits, validate the stored file, and serve downloads only to authorized users.

## Related skills

- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for repeated finalization and state reconciliation.

In a partial installation, apply the equivalent minimum checks and record any pending work.
