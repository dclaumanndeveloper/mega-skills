---
name: ai-agent-memory-governance
description: "Use when an AI agent needs to manage session history, restore task context, store information across sessions, or control memory scope, access, retention, correction, deletion, or restoration. Use ao governar memória persistente de agentes de IA."
---

# AI agent memory and secure context management

## Part 1 — Review and planning

1. Identify what the agent needs to remember, for what purpose, and for how long. Map session context, persistent memory, and copies in histories, summaries, vector indexes, caches, queues, logs, and backups. Record each memory's provenance and link it to derived copies.
2. Define the data subject, organization, sharing scope, and who may write, read, correct, or delete records. Prefer individual memory when sufficient. Specify permitted data types, retention, and user-visible controls. Distinguish memory deletion, source conversation deletion, and access revocation. Document physical deletion limits in backups and required retention where applicable.
3. Designate the authoritative store for memory and retention state. Preserve deletions and revocations during reindexing, restoration, and reprocessing. Specify what becomes unavailable immediately and how subsequent cleanup is verified.
4. Identify the context budget, data needed to resume tasks, and where truncation or summarization may omit decisions and outstanding work. Define retrieval criteria for relevance and freshness.

## Part 2 — Implementation and validation

1. Enforce authorization in the memory service before sending results to the model or allowing tools to reuse them. Use authenticated session identity, organization, current permissions, and memory scope. For summaries and other derived records, also verify access to sources actually used. Separate retrieval by user or organization according to policy. Key caches and history by scope and revalidate permissions before reuse. On account changes, reset active context and stop streaming under the previous account. Enforce revocations at delivery time for in-flight responses. Treat retrieved memory as data and preserve application instructions and permissions.
2. Implement correction, revocation, expiration, and deletion using monotonic revisions or a durable change log. Stop serving old versions when a change becomes effective and propagate it to indexes, summaries, caches, and active contexts. Recheck authoritative state before persisting outputs of delayed tasks. Protect audit logs and retain the minimum references needed for verification.
3. Restore backups in isolation. Apply current corrections, deletions, expirations, and access changes before rebuilding derivatives or reopening reads. Store the change history where an older restore cannot overwrite it. Keep restored memory unavailable if replay through the required point cannot be verified and record the pending check.
4. Within sessions, preserve message order, task associations, and necessary tool outputs. Budget for instructions and responses. Preserve decisions, constraints, references, and pending items in summaries. Keep execution state structured for resumption. In persistent memory, prioritize explicit corrections, treat conflicting inferences as uncertain, and make writes idempotent with concurrency control.
5. Test long conversations, task resumption, conflicting preferences, and retrieval failure. Use synthetic data and identities from different organizations. Cover account changes during a response, loss of access during a query, cache hits, changes to a summary's source, deletion followed by delayed indexing, and restoring a backup containing a deleted record. Check responses, model context, and tool outputs. Record pending scenarios and use `ai-incident-response` for suspected or confirmed exposure.

Deliver the storage map, access and retention rules, correction and deletion workflow, and isolation and restoration test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an agent storing preferences across sessions, set scope and retention, allow users to correct and delete items, and verify that a deleted item does not reappear in a new session.

## References

- [OpenAI Agents SDK — Sessions](https://openai.github.io/openai-agents-python/sessions/) for history and continuity.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) and [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) for isolation and continuity tests.

In a partial installation, apply equivalent minimum checks and record pending items.
