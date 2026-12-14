---
name: engineering-metrics-and-delivery-performance
description: "Use when measuring and improving software delivery performance: deployment frequency, lead time, change failure rate, recovery time, flow metrics, and running retrospectives that lead to action. Use para medir e melhorar o desempenho da entrega de software: frequência de deploy, prazo de entrega, taxa de falha, tempo de recuperação, métricas de fluxo e retrospectivas que geram ações."
---

# Engineering metrics and delivery performance

Measure how the team delivers software. Use [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for planning, [release-readiness-review](../release-readiness-review/SKILL.md) for release readiness, [incident-response](../incident-response/SKILL.md) for post-incident analysis, [slo-and-error-budget](../slo-and-error-budget/SKILL.md) for reliability objectives, and [progressive-delivery](../progressive-delivery/SKILL.md) for progressive rollout. Use metrics to evaluate the work system and keep them out of individual performance assessments.

## Part 1 — Review and diagnosis

1. Define the measurement goal, such as faster delivery, fewer failures, or less waiting. Identify who will use the numbers and what decision they will inform. Collect metrics only when they support a decision.
2. Establish deployment frequency, lead time from commit to production, change failure rate, and time to restore service. Document what counts as a deployment or failure and how timing starts and ends.
3. Add flow metrics such as cycle time, work in progress, wait time for reviews, approvals or environments, age of open items, and throughput. Identify where work waits.
4. Check data quality across the repository, CI, deployment system, and incident tracker. Document gaps, manual entries, and the effect of definition changes. Use medians and percentiles alongside averages.
5. Review incentives and side effects. Individual targets can encourage gaming. Check for counterbalancing measures such as quality, well-being, and satisfaction.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Automate collection from existing tools and publish a simple trend dashboard with definitions. Present team-level results without ranking individuals.
2. Identify where cycle time accumulates, which changes fail most often, and what delays recovery. Choose one improvement at a time and define a hypothesis and outcome metric.
3. Hold regular retrospectives. Review the data, what worked, and what impeded progress. Assign at most two actions with owners and deadlines. Review prior actions before opening new topics.
4. Run blameless post-incident reviews with a timeline, contributing factors, helpful responses, and system changes to prevent recurrence, following [incident-response](../incident-response/SKILL.md).
5. Check periodically whether improvements moved the expected metrics and whether the metrics still support decisions. Retire unused measures.

## Delivery

Deliver metric definitions, a trend dashboard or report, identified bottlenecks, improvement actions with owners and deadlines, and retrospective records.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If commit-to-production lead time is two weeks, map the waits. If review and manual approval account for ten days, automate approval for low-risk changes and track the effect on lead time.

## Related skills

- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for planning with observed throughput.
- [slo-and-error-budget](../slo-and-error-budget/SKILL.md) for reliability goals alongside delivery goals.
- [progressive-delivery](../progressive-delivery/SKILL.md) for reducing rollout risk.
- [engineering-okrs-and-one-on-ones](../engineering-okrs-and-one-on-ones/SKILL.md) for turning outcomes into team goals and coaching individuals without ranking them.

In a partial installation, apply equivalent minimum checks and record open items.
