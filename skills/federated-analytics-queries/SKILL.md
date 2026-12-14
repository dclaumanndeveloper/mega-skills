---
name: federated-analytics-queries
description: "Use when analytics queries join independent data sources at read time and need bounds on consistency, transfer, or source load (e.g. query across several databases or APIs without copying data, cross-source join, independent sources). Use ao projetar e validar consultas federadas (p. ex.: consulta que cruza vários bancos ou APIs sem copiar dados, junção entre fontes independentes)."
---

# Federated analytics queries

## Part 1 — Review and diagnosis

1. Select a pilot query and inventory sources, connectors, owners, and permissions. Specify grain, keys, types, precision, time zones, and comparison rules. Identify which data may be transferred and to which destinations.
2. Define the consistency contract. Distinguish event time from ingestion watermarks. Document tolerable lag, how to report each source's cutoff, and when a verifiable common snapshot is required. Define the impact of outages, lag, and clock skew. Distinguish an empty result from missing evidence.
3. Set latency, concurrency, transfer, and source load limits. Consider when frequency, consistency, or availability justify a materialized view. In read-only mode, deliver source mapping, risks, and a test plan.

## Part 2 — Implementation and validation

1. Configure connectors with scoped read access. Enforce consumer permissions on delegated execution, caches, and intermediate files. Revalidate authorization and age before using stored results. Use `analytics-data-access-governance` to maintain consumption controls.
2. Push filters, column selection, and aggregation down to sources when supported and semantically equivalent. Check plans and metrics by connector. Limit fan-out, concurrency, and duration and propagate cancellation when supported. Measure source bytes scanned as well as result size.
3. Normalize values and verify join cardinality and coverage. Use aligned snapshots where required by the contract. For independent cutoffs, expose actual cutoffs and verify tolerances. Return the documented error when a required source fails. If partial output is allowed, identify missing sources and represent unknown values separately from zero.
4. Compare the pilot to a reference for the same data slice. Test types, time zones, precision, missing records, join duplication, lag, source failure, restricted credentials, and cancellation. Measure latency, transfer bytes, cost, and source load. Use `database-performance-optimization` for local tuning and `read-models-and-projections` when results need materializing.

Deliver the source map, consistency contract, pilot or proposed query, operational limits, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To join database sales with data from an external service, cap transfer volume, define what happens when a source is slow or stale, and validate results against a reference copy.
