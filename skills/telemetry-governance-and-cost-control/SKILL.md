---
name: telemetry-governance-and-cost-control
description: "Use when attributing observability spend or changing telemetry ingestion, cardinality, sampling, and retention budgets. Use para atribuir custos de observabilidade ou ajustar orçamento de ingestão, cardinalidade, amostragem e retenção."
---

# Telemetry governance and cost control

## Part 1 — Review and planning

Inventory signals, owners, environments, billing dimensions and retention policies. Reconcile measured volume with billing windows and separate attributable, estimated and unassigned cost. Identify signals required by SLOs, incident investigation and retention obligations. In read-only mode, deliver the baseline and prioritized plan.

## Part 2 — Implementation and validation

1. Attribute usage by stable service and environment labels and identify the largest contributors. Set budgets and alerts per owner. Verify how the backend charges for samples, series, bytes, storage and queries where applicable.
2. Pilot changes to noisy attributes, filtering, sampling or retention with reviewed exceptions for protected signals. Separate billing estimates from observed charges. Preserve SLO denominators and test evidence availability under representative incidents before rollout.
3. Compare matched windows before and after, including delayed billing and shifted costs. Validate alert behavior and query coverage, document rollback criteria, and deliver attribution, savings, residual gaps and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Remove unbounded query parameters from metric labels and compare billed series while verifying that the availability SLO still uses the complete request count.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
