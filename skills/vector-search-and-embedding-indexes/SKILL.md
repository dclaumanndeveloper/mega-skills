---
name: vector-search-and-embedding-indexes
description: "Use when designing, operating, or tuning vector indexes for semantic and hybrid search, including embedding lifecycle, index parameters, metadata filtering, and re-indexing. Use para projetar, operar e ajustar índices vetoriais de busca semântica e híbrida: ciclo dos embeddings, parâmetros do índice, filtros por metadados e reindexação."
---

# Vector search and embedding indexes

This skill covers the **vector index and its lifecycle**. The grounded answer with citations is in `../rag-and-grounded-answers/SKILL.md`, text search is in `../application-search-and-relevance/SKILL.md` and switching providers is in `../ai-provider-migration/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Define the use case and the targets: query type, number of vectors, write rate, latency by percentile, expected recall and cost. Identify the storage (a relational database extension, a dedicated vector database or a search engine), the version and the embedding model's dimensions.
2. Gather the origin and lifecycle of the data: how documents are split into chunks, what metadata accompanies each vector (origin, version, language, tenant, permissions), how updates and deletions reach the index and what the lag is. Check that the embedding model and its version are recorded on each vector.
3. Measure the current quality and performance with a reference query set: recall and precision of the top results, latency, memory use and index build time. Identify metadata filters that degrade recall, results from another tenant and vectors of documents already deleted or without permission.

In **read-only mode**, deliver the baseline measurements and the matrix `requirement | current state | gap` and record the findings in `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Choose the index type (exact, graph-based approximate or quantization-based) by volume, available memory and the recall target, and tune the build and query parameters with measured experiments on the reference set. Use the same distance metric the model was trained with and normalize the vectors when required.
2. Combine vector and text search (hybrid) when exact terms matter, such as codes and names, with a fusion and reranking strategy evaluated on real queries. Apply metadata and permission filters in the index itself or before returning, and test recall with selective filters.
3. Ensure isolation and deletion: separate tenants by collection, partition or a mandatory filter validated on the server, and propagate deletions and access revocations to the index, including in rebuilds, according to `../privacy-rights-and-consent-management/SKILL.md`.
4. Plan reindexing for when the embedding model, the chunking or the schema changes: build a parallel index, compare quality on the reference set, shift traffic gradually and keep the rollback. Record the model and version per vector and never mix different vector spaces in the same index.
5. Validate with synthetic or authorized data: recall and latency after the load at scale, concurrent insertion and deletion, filtered queries, failure during reindexing and recovery from backup. Monitor indexing lag, sampled recall, latency and cost, and repeat the evaluation when the data or the model changes.

## Delivery

Deliver the index configuration, the reference set and the before and after metrics, the filter and isolation policy, the reindexing and rollback plan and the monitoring. Record the volumes, filters and languages not yet measured.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When changing how documents are split into chunks, build a parallel index, compare recall on reference queries with and without a tenant filter, shift traffic gradually and keep the previous index until the quality is confirmed.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
