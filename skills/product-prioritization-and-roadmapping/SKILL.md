---
name: product-prioritization-and-roadmapping
description: "Use when deciding what to build and in what order: scoring opportunities, choosing a prioritization method (RICE, MoSCoW, value vs effort), and turning the decision into a roadmap with outcomes, assumptions and review points (e.g. too many requests and one team, which feature first, roadmap for next quarter, say no to a stakeholder). Use para decidir o que construir e em que ordem: pontuar oportunidades, escolher o método de priorização (RICE, MoSCoW, valor versus esforço) e transformar a decisão em roadmap com resultados, premissas e pontos de revisão (p. ex.: pedidos demais para um time, qual funcionalidade primeiro, roadmap do próximo trimestre, dizer não a uma parte interessada)."
---

# Product prioritization and roadmapping

## Part 1 — Review and diagnosis

1. Review the backlog, customer requests, product metrics, dated commitments, capacity constraints, and stated strategy. Distinguish user problems, proposed solutions, and external obligations such as contracts or regulations.
2. Define the decision goal, time horizon, and observable outcomes such as retention, revenue, or lower costs. Record who decides and who needs to be consulted.
3. For each opportunity, record the problem, audience, evidence from data, interviews or tickets, effort range, and dependencies. Flag unsupported assumptions and identify inexpensive ways to test them.
4. Deliver the opportunity inventory, open assumptions, and proposed decision criteria. Stop at the report for analysis-only requests.

## Part 2 — Prioritization and roadmap

1. Choose and explain a method that fits the decision. Use RICE (reach, impact, confidence, effort) to compare many opportunities, value versus effort for an initial screen, or MoSCoW to scope a fixed-date release. Apply consistent criteria and record scores and rationale.
2. Use scores to inform discussion. Test sensitivity to lower confidence or doubled effort. Distinguish obligations involving security, compliance, or contracts from bets, and reserve capacity for technical debt and unexpected work.
3. Build the roadmap around outcomes and horizons such as now, next, and later. Include the problem and expected metric for each item. Commit dates only within a reliable horizon. Record assumptions, risks, dependencies, and review points for continuing, adjusting, or stopping each bet.
4. Communicate what was excluded, why, what would change the priority, and when the next review will occur. Record the applied criterion for requests that are deferred.
5. Deliver the ranked list with scores and rationale, roadmap, assumptions to test, and decision record. Use related skills for pricing or packaging, experiments, and estimation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For ten feature requests and one team, score each request with RICE using usage data. Separate the contractual request with a deadline, test the ranking with pessimistic effort estimates, and publish a roadmap with three horizons, expected measures, and the next review date.

## Related skills

- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) for turning feedback into evidence.
- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for detailing the chosen opportunity.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for delivery estimates and planning.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) for technical debt in the roadmap.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for validating bets before investing.
- [engineering-okrs-and-one-on-ones](../engineering-okrs-and-one-on-ones/SKILL.md) for turning roadmap outcomes into team OKRs.

In a partial installation, apply equivalent minimum checks and record open items.
