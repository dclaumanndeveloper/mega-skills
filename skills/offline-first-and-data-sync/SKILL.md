---
name: offline-first-and-data-sync
description: "Use when adding offline reads, offline edits, or data synchronization to web applications. Use ao planejar, implementar ou testar consulta e edição offline com sincronização."
---

# Offline web applications and data synchronization

## Part 1 — Reading and planning

1. Review routes, data sources, API contracts, session handling, and existing caches. Identify supported browsers, requirements for an initial online visit, and journeys that must open, read, or edit data offline.
2. Define what data may stay on the device for each resource, for how long, and how to show its last refresh. Document what happens when storage is full or unavailable, the session expires, the user signs out, or the account changes.
3. Map writes, record dependencies, and server validation rules. Define how to handle concurrent edits, simultaneous deletes, and permissions revoked while offline. Require explicit conflict resolution where automatic merging could lose data.
4. Deliver the offline journey matrix, synchronization strategy, and acceptance criteria. For assessment requests, stop after the report.

## Part 2 — Implementation and testing

1. Reuse application infrastructure. Where appropriate, use a service worker and versioned cache for the UI and static assets. Store readable records in structured local storage such as IndexedDB. Isolate accounts, enforce retention, and clear data as required on sign-out or account switching.
2. Save the local edit and queue the operation in one transaction where supported. Use stable operation IDs, preserve order for dependent changes, and show pending, confirmed, conflicted, and failed states. If the local write fails, tell the user the edit is still unsaved.
3. Resume sending when connectivity returns and offer a manual retry. Support recovery even when background sync is unavailable. On the server, revalidate identity, permissions, and data, enforce idempotency, and check the expected record version before writing.
4. Keep pending edits until durable confirmation or resolution of a rejection. Use backoff for transient failures and offer explicit conflict resolution. Preserve pending operations during app updates and test local storage migrations.
5. Test the first visit offline, reads after an online visit, offline edits, closing and reopening, connection loss during submission, replay without duplicate effects, concurrent edits, remote deletion, account switching, and app updates with pending operations.
6. Deliver changes, test results, and observed browser limitations. Document how to identify pending operations and restore synchronization.

### Example

For an offline notes app, save edits locally and synchronize them when connectivity returns. Define the conflict rule and test simultaneous edits to the same note on two devices.

## Related skills

- [cache-strategy-and-invalidation](../cache-strategy-and-invalidation/SKILL.md) for cache and invalidation policies.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for retries and confirmation of uncertain outcomes.
- [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) for simultaneous editing by multiple users.

In a partial installation, apply the equivalent minimum checks and record any pending work.
