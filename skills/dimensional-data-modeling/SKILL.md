---
name: dimensional-data-modeling
description: "Use when designing analytics facts, dimensions, or a star schema and validating aggregation across report grains. Use ao modelar fatos e dimensões para relatórios e evitar dupla contagem."
---

# Dimensional modeling for analytics

## Part 1 — Reading and diagnosis

1. Choose an analytical question and document the sources, metrics and dimensions needed. State the granularity of each table in one sentence, such as one row per item sold. Define source keys and distinguish event facts, periodic snapshots and accumulating snapshots when applicable.
2. Classify measures as additive, semi-additive and non-additive. Define how to aggregate monetary values, balances and ratios. Keep measures of different granularities separate, or document an allocation rule that preserves the original total. Verify join cardinality and many-to-many relationships.
3. Define shared dimensions, natural and surrogate keys, attribute history and the behavior when late facts or dimensions arrive. Specify which attributes can be updated and which require a new historical version. In read-only mode, deliver the model and the validation plan.

## Part 2 — Implementation and validation

1. Build a pilot star schema for the chosen analysis. Ensure uniqueness at the declared grain. When associating facts with a dimension that has history, use the version valid at the time of the fact and make sure the join finds at most one version. For a dimension that is still missing, apply the documented policy, such as an unknown member with a later correction.
2. Implement repeatable loads. Handle late data and corrections without generating additional rows for the same fact identity. For attributes with SCD 2 history, preserve validity intervals without overlap. Define when to redo the association of affected facts and how to publish report corrections. Use `temporal-data-modeling` if you also need to query the knowledge available at the record's date.
3. Test uniqueness, join coverage, granularity and totals by dimensions and periods. Compare with the source on the same slice. Include an order with several items, a return when applicable, a late fact, a dimension change and a repeated load. Sum the order total at the order grain and check that the join to the items doesn't multiply it. When there is allocation, reconcile the portions with the total.
4. Record lineage, formulas and evidence. See `data-quality-validation` for continuous checks and `data-lineage-catalog` for the provenance of fields. Compare the model's performance and cost for representative queries before widening the scope.

Deliver the star schema, the granularity statement, the matrix of dimensions and metrics, the load strategy and the reconciliation results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For sales by product and customer, define the fact table's grain, create the dimensions and test that summing across different dimensions doesn't count the same value twice.
