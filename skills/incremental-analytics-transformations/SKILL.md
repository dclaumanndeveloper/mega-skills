---
name: incremental-analytics-transformations
description: "Use when routinely updating analytics tables from changed records and verifying parity with a full rebuild (e.g. incremental load, process only new or changed rows, deletes and updates, compare with full refresh). Use ao projetar ou revisar transformações incrementais para analytics (p. ex.: carga incremental, processar só linhas novas ou alteradas, exclusões e atualizações, comparar com recarga completa)."
---

# Incremental transformations for analytics

## Part 1 — Reading and diagnosis

1. Define the grain and key of the output. Inventory the sources, joins, aggregations and dependencies that can change data already published. Record how to detect inserts, changes and deletions, including changes in dimensions and values that arrive late.
2. Define a logical read point and a reliable cursor. Distinguish business date, modification and ingestion. Verify how to break ties between equal positions and what can arrive outside the queried window. A re-read window covers the expected lateness, but needs a strategy for even older records and for deletions that don't show up at the source.
3. Define how to find the affected set, including the previous and new keys or partitions when a record changes category or period. Choose between a key-based update, partition replacement and a broader rebuild according to the dependency. In read-only mode, deliver the impact map and the test cases.

## Part 2 — Implementation and validation

1. Pin the interval and the input versions before computing. Resolve duplicates by the source's reliable order. When there is movement between groups, derive the impact from both the previous and the current state. Recompute the affected aggregations with all relevant records. Remove rows or groups that no longer exist according to the output's contract.
2. Write with the target's transactional or versioned guarantee. Advance the checkpoint only after the output is confirmed. If the checkpoint and the output cannot be written in the same transaction, use a stable run identity and reconcile its result before repeating. Prevent an old attempt from overwriting a newer version.
3. Compare the incremental transformation with a full recompute into an isolated output, using the same logical point and the same rule versions. Verify keys, removed rows, measures and aggregates per slice. Include a change of category or partition, deletion, out-of-order arrival, dimension change and a repeat after a failure between the write and the checkpoint.
4. Measure the volume processed, time, cost and lag. When a change cannot be identified with confidence, delimit the impact and use `historical-data-backfill` to recompute the authorized slice. See `change-data-capture` to obtain changes and `data-pipeline-orchestration` to coordinate inputs and publication.

Deliver the incremental strategy, the checkpoint contract, the equivalence criteria and the results compared with the full rebuild.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To update a daily table with only the changed records, define the key and the change marker, handle deletions and periodically compare the result with a full rebuild.
