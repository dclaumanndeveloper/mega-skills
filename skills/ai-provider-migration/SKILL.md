---
name: ai-provider-migration
description: "Use when switching AI providers or moving provider-dependent sessions, tool calls, embeddings, or retrieval indexes. Use ao planejar ou executar uma migração entre provedores de IA."
---

# AI provider portability and migration

## Part 1 — Reading and planning

1. Inventory models, endpoints, regions, credentials, SDK versions, prompts, context limits, streaming, structured outputs, tool calls, and dependencies on provider IDs. Include sessions, files, asynchronous jobs, embeddings, indexes, caches, and telemetry.
2. Compare capabilities, quality, latency, limits, and cost for representative operations. Verify regional, retention, logging, and data-use requirements for inference, embeddings, and supporting services. Send only data authorized for the destination purpose and region, including mirrored traffic, fallbacks, retries, reindexing, telemetry, support, and testing.
3. Plan for open sessions, running tools, queued tasks, and persisted data. Identify workflows that can be rebuilt from application state, those that must finish with the source provider, and cases that need a new session. Define acceptance metrics, cutover, rollback window, and source retirement criteria.

## Part 2 — Implementation and validation

1. Reuse the application's interface where possible. Adapt messages, streams, structured outputs, errors, limits, and tool calls to provider capabilities. Contract-test success, cancellation, interrupted streams, malformed outputs, rate limits, and fallback. Record the actual provider, region, and version without exposing sensitive data.
2. Keep active sessions and jobs pinned to the source while authorized and compatible. Transfer only authorized application state and create new IDs on the destination. Keep one execution route for externally state-changing operations, including mirrored tests. Before retrying, reconcile external effects by operation ID and destination state. Keep uncertain outcomes under review.
3. For RAG, build a parallel index from authorized sources when embeddings or their representation change. Isolate vector spaces by configuration and validate dimensions, permissions, updates, and deletions during ingestion. Compare coverage, retrieval quality, latency, and citations on representative queries. Switch the query embedding model and index together. Retain a compatible rollback pair through the agreed window and keep its deletions and access controls current.
4. Run reproducible evaluations with synthetic or authorized data on both providers. Compare critical workflows by cohort and use case. Use `ai-progressive-delivery` for staged traffic and `llm-routing-and-fallback` for multiple destinations. Rehearse restoring a compatible combination of model, session, tools, and retrieval before expanding. If the original provider is unavailable or outside policy, test an authorized recovery mode.
5. After the agreed window, inspect remaining sessions, queues, and indexes before authorized deactivation. Revoke unused credentials, review retention obligations, and record remaining dependencies.

Deliver the compatibility matrix, migration and rollback plans, integration changes, test results, and outstanding work by environment or workflow.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When switching AI providers, compare responses on an evaluation set, adapt tool calls and embeddings, rebuild the index if vectors change, and retain the old provider for rollback.
