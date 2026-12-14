---
name: document-database-modeling
description: "Use when designing document database schemas, choosing embedded data versus references, or reviewing document growth and atomic update boundaries. Use ao modelar coleções e documentos com base nos acessos e na consistência."
---

# Document database modeling

## Part 1 — Review and diagnosis

1. Map queries, filters, sorting, pagination, and writes. Record frequency, cardinality, and expected growth. Identify data read together, data updated independently, and invariants each operation must preserve.
2. Compare embedding data, storing references, and copying selected fields. Embed bounded data when it makes sense to read and update it with the document. Use references for independent lifecycles or unbounded collections. Define a source of truth and acceptable lag for each derived copy. Distinguish an intentional historical snapshot, such as the price paid, from a current description that can change.
3. Identify engine size limits, contention, and atomicity guarantees. For cross-document invariants, check whether a supported atomic operation can preserve them or whether a transaction or reconciliation is needed. Record older document versions, missing fields, and read guarantees during transition. In read-only mode, deliver the design and risks with evidence.

## Part 2 — Implementation and validation

1. Model a pilot collection with stable identifiers, schema validation, and indexes aligned with actual access patterns. Move unbounded lists to a paginated collection or explicitly cap the embedded portion. Define reader behavior when a reference is missing, deleted, or inaccessible.
2. Apply atomic or conditional updates according to required guarantees. Define retry and concurrency behavior, including concurrent changes to different fields. Where applications maintain derived copies, test propagation and recovery after partial failure. Preserve historical fields according to business rules.
3. Validate readers and writers against coexisting document versions. Distinguish absent, null, and defaulted fields. Use gradual validation and a compatible migration mechanism as needed. For changes under live traffic, see `zero-downtime-schema-migrations` and confirm the document database's specific guarantees.
4. Test the main query, documents near their size limit, concurrent updates, legacy data, and invalid references through the actual entry point. Use an order with a frozen price, updated description, and growing event history to validate the design. Compare examined documents, latency, and write cost at representative scale. Use `database-performance-optimization` for deeper plan analysis.

Deliver the collection design, embedding and referencing decisions, consistency boundaries, legacy version strategy, and test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For orders with line items, evaluate embedding for single-read retrieval and references for unbounded item counts. Confirm document size limits and required atomic updates.

## Related skills

- [graph-data-modeling-and-queries](../graph-data-modeling-and-queries/SKILL.md) for modeling relationships as a graph.
- [geospatial-data-modeling-and-queries](../geospatial-data-modeling-and-queries/SKILL.md) for geospatial modeling.

In a partial installation, perform equivalent minimum checks and record pending items.
