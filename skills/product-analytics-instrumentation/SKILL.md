---
name: product-analytics-instrumentation
description: "Use when auditing product analytics, designing a tracking plan, instrumenting product events, or building and validating funnels and dashboards (e.g. event tracking plan, funnel analysis, analytics numbers that do not match the database). Use também para auditar analytics de produto, definir plano de eventos e validar funis e painéis (p. ex.: plano de eventos, análise de funil, métricas do produto que não batem com o banco)."
---

# Product analytics instrumentation

Audit the current measurement and implement events, collection and dashboards according to the decisions the project needs to make.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Audit and plan

- Detect existing SDKs, destinations, schemas, pipelines and dashboards. Map flows and sources of truth. Identify events that are missing, duplicated, without a consumer or with a divergent definition.
- Version a plan per event with name, version, purpose, emission condition, client or server origin, allowed properties, identity, deduplication key and owner. Define the unit, population, denominator and window of each metric.
- Classify the data and follow the project's consent and retention requirements. Remove unnecessary personal information and secrets. Avoid collecting free text, full URLs, credentials and payment information. Use [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) when applicable.

## 2. Implement reliable collection

- Reuse the available SDKs and infrastructure. Use client events for interactions observed in the interface and server events for confirmed outcomes, such as a persisted order. For transactional outcomes whose delivery is required, use the project's reliable mechanism, such as an outbox.
- Use a stable identifier per business occurrence. Keep the same identifier across retries and deduplicate at the appropriate destination. Distinguish event time from ingestion time. Handle lateness, order, environments, internal traffic and repetition without changing the business results.
- Separate anonymous and authenticated identities according to the policy. Preserve isolation between organizations. If there are experiments, record assignment and exposure according to [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md).

## 3. Build and verify dashboards

- Define the funnel, denominator, order of steps, rule for repeats, window and timezone. Version queries and dashboard configuration when the stack allows. Show coverage and refresh lag.
- In a test environment, walk through the success and failure flow, repeat delivery of an event and check the allowed payload, the destination and the counts. Cover cancellation or absence of consent when applicable.
- Reconcile metrics with the source of truth on the same slice, using equivalent environments, states, eligibility rules and windows. Explain differences by lateness, consent, filters or failures. Record gaps without replacing missing data with zero.

## 4. Deliver

Include the inventory, event plan, changes to collection, queries or dashboards, reconciliation evidence and pending items per environment, reporting gaps and divergences in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Record divergences under investigation and dashboard links when verified. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For checkout, record the opening on the client and the completion after the order's confirmation on the server. Use a stable completion identifier to deduplicate retries. Compare the funnel with the orders confirmed in the same period and the same population before using the metric in an A/B test.

## Related skills

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) to design readable and correct dashboards.
- [recommendation-and-ranking-systems](../recommendation-and-ranking-systems/SKILL.md) for the events that feed recommendations.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) to combine feedback with usage data.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
