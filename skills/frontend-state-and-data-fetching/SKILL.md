---
name: frontend-state-and-data-fetching
description: "Use when designing or reviewing how a web frontend manages state and fetches data: server cache versus client state, loading and error states, mutations, forms, and consistency. Use para projetar ou revisar como o frontend web gerencia estado e busca dados: cache do servidor e estado do cliente, carregamento e erro, mutações, formulários e consistência."
---

# Frontend state and data fetching

This skill covers **application state and data flow to and from the server**. See [react-component-composition](../react-component-composition/SKILL.md) for component APIs, [react-nextjs-performance](../react-nextjs-performance/SKILL.md) and [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for loading performance, [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) for offline use, and [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) for server updates.

## Part 1 — Reading and assessment

1. Classify existing state into four types. Identify cached server data, UI state such as open dialogs and active tabs, form state, and navigation state in the URL. Assign an owner and appropriate tool to each type to avoid bugs caused by mixing them.
2. Find duplicate state, copies of server data in global state, `useEffect` calls used to synchronize state, and repeated requests for the same data.
3. Review the states for each query, including loading, empty, error, stale data shown during refresh, and partial failure. Check cancellation of obsolete requests, races caused by out-of-order responses, and retries.
4. Review optimistic mutation updates and rollback on error, invalidation or refresh of related data, duplicate submission prevention, and field-level errors.
5. Decide which filters, page numbers, and sort settings belong in the URL so they survive sharing and reload. Identify tokens and other sensitive data to keep out of browser storage.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Use the stack's server data cache, such as TanStack Query, SWR, or the framework cache, for responses. Reserve global state for data genuinely shared by client components.
2. Define stable query keys, freshness windows by data type, invalidation after mutations, and retry limits for transient failures.
3. Standardize loading, empty, and error states with reusable components. Show stale data with a refresh indicator while retrieving updated data.
4. Validate forms on the client for feedback and on the server for enforcement. Preserve user input after errors, disable submission while a request is in flight, and handle version conflicts.
5. Test loading, errors, empty results, slow and out-of-order responses, failed mutations and optimistic rollback, navigation with URL filters, and cache clearing on account switches.

## Deliverables

Deliver the state map by type and owner, changes, edge-case tests, and decisions on caching, invalidation, and storage.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a task list copied into global state goes stale, move it into the query cache. Optimistically update a task on completion and roll back on failure. Keep the filter in the URL and clear the cache when switching accounts.

## Related skills

- [react-component-composition](../react-component-composition/SKILL.md) for APIs of components consuming this state.
- [react-nextjs-performance](../react-nextjs-performance/SKILL.md) for server-side data fetching and loading performance.
- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) for offline data and edits.

In a partial installation, apply the equivalent minimum checks and record any pending work.
