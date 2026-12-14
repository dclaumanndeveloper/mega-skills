---
name: slo-and-error-budget
description: Use when defining reliability indicators and objectives, reporting error budgets, or implementing SLO dashboards, burn-rate alerts, and release checks. Use também para definir SLIs e SLOs, auditar orçamento de erros e configurar alertas ou gates de release.
---

# Reliability targets and error budget

Define indicators from critical journeys and implement checks that help decide when to fix the service, widen a deploy or pause a release.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Define and measure

- Identify the service, environment, journey, owner and impact on those who use it. Define the indicator (SLI), the eligible population, the good events, the source, the window and the exclusion rules. For asynchronous flows, measure the result completed within the deadline when that is the commitment.
- Measure the baseline. Propose a target (SLO) and window based on the impact and the observed capacity. Record whether the window is rolling or calendar-based. For event-based indicators, with N eligible events, the budget is N × (1 − target), and its consumption is bad events ÷ budget. For burn rate, divide the proportion of bad events in the evaluated window by the permitted fraction of failures. Treat the absence of traffic, loss of telemetry and ingestion lag as explicit states.
- Deliver the report with the definition, target, period, volumes, result, budget used and remaining, coverage and limitations.

## 2. Implement metrics, dashboards and alerts

- Reuse [microservices-observability](../microservices-observability/SKILL.md) to instrument signals. Version queries and dashboards. Show the target, good and bad events, budget and burn rate per window. Use counters or aggregations that preserve the denominator and avoid duplicates.
- Configure fast and sustained burn alerts with long and short windows that must agree for the alert to fire, where applicable. Define thresholds according to the fraction of the budget consumed in each window. With low traffic, evaluate the sample size and use complementary synthetic checks when appropriate. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) for routing and authorized delivery tests.
- Test with controlled series or events. Cover a healthy period, a transient spike, sustained consumption, missing data and recovery. Check the counts against the source and verify the dashboard and the alerts in the authorized environment.

## 3. Integrate with release review

- Define with the owner when to alert, pause or block publishing, which releases have an exception, who authorizes and when releasing can resume. For a lack of evidence, apply the project's policy and record the result as pending. Preserve the authorized flow for urgent reliability or security fixes.
- Integrate the result into the real publishing path when provided for in [release-readiness-review](../release-readiness-review/SKILL.md). Confirm the environment, the window and the freshness of the measurement before the decision. Test one candidate that passes and another that should pause or block according to the policy.
- Deliver the configuration, evidence, decisions per environment and activation items still pending, reporting deviations and risks in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Record which checks were run and which depend on access or integration. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To complete 99.9% of eligible checkouts within two seconds over a rolling 30-day window, count as good only the checkout confirmed within the deadline. With 100,000 eligible events, the budget is 100 failures. If there are 50 bad results, half the budget has been consumed. Use the alert windows to tell a brief spike from a sustained degradation.

## Related skills

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) to combine reliability targets with delivery metrics.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
