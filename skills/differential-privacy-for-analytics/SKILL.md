---
name: differential-privacy-for-analytics
description: "Use when designing or auditing differentially private aggregate releases with bounded contributions and a shared privacy budget. Use ao planejar, implementar ou revisar divulgações de estatísticas protegidas por privacidade diferencial."
---

# Releasing statistics with differential privacy

## Part 1 — Review and diagnosis

1. Map statistics, audiences, filters, channels, frequency, and prior releases. Identify overlap of people across groups, periods, dataset versions, and channels. Include auxiliary tables and totals that could allow inference by differencing.
2. Define the protected unit, usually a person, and adjacency, such as adding or removing all of their contributions. Identify plausible per-unit bounds on records, groups, and magnitude. Check the effect of joins that multiply rows.
3. Agree on the global privacy budget with owners, including its parameters (ε and δ as appropriate), composition model, and per-metric utility criteria. Record assumptions and prior releases without a formal guarantee. If history is incomplete, scope the guarantee to the releases covered by accounting.
4. Classify dimensions and categories as public or derived from private data. Define acceptable error for counts, rates, and means, including rare groups and small denominators.

In **read-only mode**, deliver the inventory, threat model, proposed budget, and validation plan. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Bound contributions by protected unit after joins and before aggregation. Use an established library supporting the selected mechanism, sensitivity, and adjacency model. For rates and means, use a dedicated mechanism or combine protected components, account for both, and follow the policy for small noisy denominators.
2. Use categories determined by public information or differentially private partition selection with budget accounting. Avoid thresholds based on exact private counts. Where applicable, derive totals and format results by post-processing protected aggregates.
3. Track the budget in a transactional ledger shared across channels. Compose overlapping releases with an accountant suitable for the mechanism. Use parallel composition only when protected units are demonstrably disjoint. Reject releases beyond the budget.
4. Identify each release by normalized query, snapshot, mechanism configuration, and budget scope. Reserve budget atomically, persist one result before exposing it, and reuse it on retries. Check the ledger after a timeout and retain the charge if publication may have occurred. Protect raw data, exact counts, seeds, and randomness state in logs, errors, and artifacts.
5. Test on synthetic data with known accounting outcomes. Cover extreme contributions, joins, overlapping cohorts, rare or empty categories, exhausted budget, and concurrent retries after timeouts. Verify that retries return the same artifact without additional spend and that failures before or after publication cannot expose a release without a ledger entry.
6. Measure error, clipping bias, and utility by group size across multiple synthetic simulations. Record bounds and apply the same accounting to new metrics and corrections that produce a new result. Publish after verifying policy, budget, and channel authorization.

## Deliverables and limits

Deliver versioned configuration, tests, the budget ledger, threat model, and utility report. Explain which releases and populations the guarantee covers.

See `../analytics-data-access-governance/SKILL.md` for permissions and `../analytics-semantic-layer/SKILL.md` for metric definitions. In a partial installation, use project controls and definitions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To publish counts by region, bound each person's contribution, add noise calibrated to the shared privacy budget, and record each release's spend to stay within the limit.
