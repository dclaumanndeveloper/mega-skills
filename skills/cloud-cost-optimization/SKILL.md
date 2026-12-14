---
name: cloud-cost-optimization
description: Use when auditing infrastructure spending, estimating savings, or implementing and validating authorized cloud cost optimizations. Use também para auditar custos de infraestrutura em nuvem, estimar economia e otimizar gastos autorizados.
---

# Infrastructure cost optimization

Identify the source of spending, propose measurable adjustments and preserve the service's performance and reliability targets.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Audit and establish the baseline

- Confirm accounts, projects, environments, period, currency and authorized access. Use invoices, billing exports and usage metrics in read mode. Reuse tags and cost centers. Mark shared spending and estimated allocations.
- Record whether the basis includes taxes, discounts, credits, negotiated prices and amortized commitments. Treat incomplete periods and data not yet billed as provisional. Compare equivalent periods.
- Attribute the cost to whoever generates it (showback or chargeback): tag resources with team, product and environment, handle shared cost with a documented allocation rule and publish the cost per team so each one answers for it. Break the variation down by service, billing unit, volume and effective price. When data exists, calculate cost per relevant unit, such as a completed order or a successful request, and identify the coverage. Assess compute, database, storage, data transfer, logs and temporary resources according to the evidence.
- Consult the current price table and contract to estimate savings. Include transition costs, minimum charges, commitments, traffic and seasonality effects. Record assumptions and present ranges when the estimate depends on future usage.

## 2. Prioritize and apply authorized adjustments

- Record for each proposal the owner, comparison basis, estimated savings, effort, risk, dependencies, acceptance conditions and rollback. Consider the capacity measured in [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) and the targets from [slo-and-error-budget](../slo-and-error-budget/SKILL.md).
- Consider resizing, autoscaling, execution windows, log retention and removal of resources confirmed as idle. Use [unused-code-and-data-cleanup](../unused-code-and-data-cleanup/SKILL.md) and [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) when the proposal affects data. Preserve recoverability and retention requirements.
- Apply changes in the authorized environment and through the project's normal flow. Review the [infrastructure as code](../infrastructure-as-code/SKILL.md) plan when applicable. Make adjustments in stages and verify health after each stage. Explicitly confirm irreversible deletions and financial commitments before executing.

## 3. Validate and deliver

- Compare performance, errors, capacity and reliability before and after under comparable conditions. If the adjustment exceeds the agreed limits, revert according to the authorized plan.
- Compare absolute cost and unit cost over equivalent windows. Track billing lag and keep the savings as estimated until there is billed evidence. Record recurring savings and the net effect after transition costs, when measurable.
- Deliver a prioritized report, sources, changes made, checks, estimated or observed savings and pending items, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. If requested, configure budgets and alerts at the authorized destination and validate delivery. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the database bill goes up, compare the volume of operations and the cost per order. If the database keeps spare capacity at peaks, test a smaller configuration while keeping the service's targets. Verify latency and errors after the change and confirm the savings when there is a comparable billing window.

## Related skills

- [data-warehouse-cost-governance](../data-warehouse-cost-governance/SKILL.md) to control data warehouse costs.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) to measure and reduce emissions alongside cost.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
