---
name: user-onboarding-and-activation
description: "Use when designing or improving the first-use experience of a product: defining the activation milestone, onboarding steps, empty states, checklists, lifecycle messages and the metrics that show whether new users reach value (e.g. users sign up and never come back, drop-off after signup, first-run tutorial, activation rate). Use para projetar ou melhorar a primeira experiência de uso de um produto: marco de ativação, etapas de integração, estados vazios, listas de tarefas, mensagens de ciclo de vida e as métricas que mostram se novos usuários chegam ao valor (p. ex.: usuários se cadastram e não voltam, abandono após o cadastro, tutorial do primeiro acesso, taxa de ativação)."
---

# User onboarding and activation

## Part 1 — Review and diagnosis

1. Review the journey from signup to first value, including screens, emails, empty states, requested permissions, and tracked events. Identify user types and what each wants to accomplish first.
2. Define activation as an observable milestone associated with retention, such as creating a first project or inviting a teammate. Justify it with evidence or a hypothesis and measure time to reach it.
3. Build a signup-to-activation funnel with rates and timing per step, acquisition source, and user type. Find drop-offs and investigate using session recordings, tickets, and interviews before proposing changes.
4. Deliver the proposed milestone, measured funnel, ranked drop-off hypotheses, and candidate fixes. Stop at the report for diagnostic requests.

## Part 2 — Implementation and validation

1. Shorten the path to value. Ask for essentials, defer settings and invitations, use defaults and imported data where practical, and offer a working example. Use empty states that explain the next action and short checklists tied to activation.
2. Adapt to user type and context. Make guides and tips optional, resumable, and accessible by keyboard and screen reader. Respect consent and communication preferences.
3. Trigger lifecycle messages such as welcomes, reminders, and milestone celebrations using events. Limit frequency, provide an easy opt-out, and guide users to the next action. Use [transactional-notifications-and-delivery](../transactional-notifications-and-delivery/SKILL.md) for delivery.
4. Instrument each step and milestone with consistent event names. Set guardrail metrics such as complaints, cancellations, and support tickets. Run an experiment when traffic permits. Otherwise, compare cohorts cautiously and document limitations.
5. Deliver the changes, milestone and metrics, test results, and monitoring plan. Record deferred work and hypotheses still lacking evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If half of signups never create their first project, define project creation as activation, offer a sample project in the empty state, remind only those who have not completed the step after two days, and compare activation with a control group.

## Related skills

- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for funnel events and metrics.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for validating changes.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) for the journey before signup.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessible guides and flows.
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) for consent and communication preferences.

In a partial installation, apply equivalent minimum checks and record open items.
