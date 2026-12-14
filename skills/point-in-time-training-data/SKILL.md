---
name: point-in-time-training-data
description: "Use when building or auditing historical machine learning datasets for point-in-time correctness, late data, or label maturity. Use para montar ou auditar datasets históricos de ML, prevenir vazamento temporal e validar a maturidade dos rótulos."
---

# Point-in-time correct historical ML datasets

## Part 1 — Reading and assessment

1. Define the example grain, entity, decision timestamp, and eligible population at each date. Document time zones, precision, and the rule for data timestamped at the same instant as the decision. Exclude ties when ordering cannot be established.
2. For each feature, record event time, when each version became available for inference, and the source of that evidence. Account for ingestion, publication, and materialization delays. Check whether history preserves versions, corrections, and deletions. If availability cannot be reconstructed, document affected coverage and exclude the feature or replace it with one from a verifiable source.
3. Separate the label observation window from the feature cutoff. Define the start, end, and confirmation lag. Identify examples without sufficient follow-up and decide whether to exclude them or represent them as censored.

In **read-only mode**, deliver the source and cutoff matrix, reconstructible coverage, and validation scenarios. Record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Perform point-in-time joins by entity and example. Use only facts applicable at decision time and versions available by that cutoff. Select each eligible version with deterministic tie-breaking and honor deletions known by then. Use the same cutoff for aggregates across all sources.
2. Compute labels separately using the defined horizon and observation cutoff. Treat an absent outcome as negative only when the window has matured and source coverage is confirmed. Keep examples pending or censored for incomplete windows or missing partitions. Split training, validation, and testing by time, and verify that training labels were available at the simulated training cutoff. Fit imputers and other learned transformations only on training data.
3. Test with synthetic data and known outcomes. Include late arrival, retroactive correction, retroactive deletion recorded after cutoff, missing label partitions, timestamp ties, missing history, join duplication, and immature labels. For example, a dispute recorded days after a purchase may inform a fraud label while remaining outside the features for that decision.
4. Check that there is one row per example, verify coverage, and ensure features contain no future records. If inference logs are available, compare reconstructed features with values actually served. Repeat the extraction using the same versions and verify keys and values or a canonical checksum.

## Deliverables and limits

Deliver transformations and tests, the dataset version, and a manifest with sources and snapshots, code version, time cutoffs, label definitions, split criteria, and results. Report excluded features, coverage, and outstanding checks.

See `../machine-learning-development/SKILL.md` for training and `../historical-data-backfill/SKILL.md` for operational backfills. In a partial installation, use equivalent project workflows and retain point-in-time validation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To predict churn, build each example as of its decision time and use only features available then, accounting for ingestion lag. Keep the label window separate, exclude examples with insufficient follow-up, and verify that a feature calculated after the cutoff is absent from training.

## Related skills

- [reproducible-data-sampling](../reproducible-data-sampling/SKILL.md) for reproducible sampling.

See [ml-feature-serving-and-consistency](../ml-feature-serving-and-consistency/SKILL.md).
