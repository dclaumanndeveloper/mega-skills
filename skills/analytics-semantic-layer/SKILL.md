---
name: analytics-semantic-layer
description: "Use when reports or tools need shared, versioned analytics metrics or disagree on the value of a metric. Use ao definir e publicar métricas reutilizáveis em uma camada semântica."
---

# Semantic layer and shared metrics

## Part 1 — Reading and diagnosis

1. Choose a metric and map its consumers, owners and current formulas. Compare the slices that give different results. Distinguish metrics with the same name that answer different questions.
2. Define the reference specification with the owner. Record the formula, unit, granularity, allowed dimensions, join rules, default filters, calendar and timezone. For ratios, define the numerator, denominator, aggregation and handling of a zero denominator. For monetary values, record the currency and conversion criteria when applicable.
3. Define which date assigns a fact to a period, how to handle lateness and reversals and when a period is considered closed. Identify the metric's revision and the data version or cutoff needed to reproduce a published number. In read-only mode, deliver the divergences, the proposed specification and the acceptance criteria.

## Part 2 — Implementation and validation

1. Publish the definition in a versioned artifact that consumers can use, such as a semantic model, a view or a metrics API. Reuse the tables and grain defined by `dimensional-data-modeling`. Prevent joins outside the contract from multiplying facts and apply data permissions at the query point. Record lineage with `data-lineage-catalog`.
2. Migrate two pilot reports to the common definition. Preserve legitimate slices and remove equivalent local formulas after validating the switch. For breaking changes, distinguish the new version, preserve access to the previous one during the transition when needed and plan the retirement with the consumers.
3. Validate against the authorized source and a sample with known totals. Compare the reports with the same filters, version and data cutoff. Include a late reversal, a period boundary, missing data and aggregation by dimensions. If a closed period is corrected, confirm the agreed behavior for the number already published and the revised one.
4. Record the result of the comparisons and the intentional divergences. Use `data-quality-validation` for freshness and integrity checks. Document the handling of stale data, who maintains the calculation and the consumers still pending.

Deliver the versioned definitions, the data origin, the consumer registry and the evidence of consistency between reports.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When two reports diverge on the value of revenue, define the metric once in the semantic layer, version it, point both reports to it and compare the results with the reference query.

## Related skills

- [dimensional-data-modeling](../dimensional-data-modeling/SKILL.md) to model facts and dimensions.
- [federated-analytics-queries](../federated-analytics-queries/SKILL.md) to query several sources without copying them.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) to present the metrics in charts and dashboards.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
