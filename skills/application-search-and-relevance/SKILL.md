---
name: application-search-and-relevance
description: "Use when implementing or tuning application search with database full-text search or dedicated search engines. Use ao planejar, implementar ou avaliar busca interna, indexação e relevância."
---

# Application search and result relevance

## Part 1 — Reading and planning

1. Review schema, data sources, permissions, and search entry points. Identify languages, searchable fields, filters, ordering, pagination, and no-results behavior.
2. Build representative queries and expected results, including exact names, synonyms, accents, typos, and combined filters. Set top-result relevance, p95 latency, and index freshness criteria.
3. Compare native full-text search with engines such as OpenSearch or Meilisearch based on stack capabilities, volume, update frequency, and operational cost. Choose an approach and document how to measure its limits.
4. Map authorization and fields permitted in snippets, suggestions, counts, and facets. Deliver findings, acceptance criteria, and an implementation plan. Stop here for reviews.

## Part 2 — Implementation and testing

1. For database search, use the dialect's full-text features and indexes compatible with filters. Parameterize queries, sort with a stable tie-breaker, and verify execution plans at representative volume.
2. For dedicated engines, use stable IDs and keep the source system authoritative. Plan initial loading and idempotent updates and deletions, with version checks for late events. Test rebuilding and reversible index switching where supported.
3. Enforce tenant isolation and authorization server-side before returning results, facets, counts, or suggestions. Handle revocations and deletions during index lag. If permissions are stale, verify against an authoritative source or restrict results.
4. For autocomplete, use prefix indexing or engine suggesters. Debounce and cancel stale requests, limit suggestions, enforce permissions, and rank by popularity and relevance without exposing sensitive terms. Handle empty, short, and misspelled input and measure keystroke-to-result latency. Tune analyzers, weights, synonyms, and typo tolerance against reference queries. Compare relevance before and after and test pagination, updates, deletion, reprocessing, outages, and account isolation.
5. Deliver changes, relevance and latency results, and operational procedures. Track no-result queries, errors, and index lag with minimal retention of personal search data.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For irrelevant product results, begin with database full-text search, create a query set with expected results, tune weights and synonyms, and measure relevance before and after.

## Related skills

- [recommendation-and-ranking-systems](../recommendation-and-ranking-systems/SKILL.md) for behavior-based recommendations.

In a partial installation, apply the equivalent minimum checks and record any pending work.
