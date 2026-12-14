---
name: usability-testing-and-ux-research
description: "Use when planning and running usability tests or user research on an interface, then turning the observations into prioritized, verifiable fixes (e.g. user interviews, why users drop off, is the interface easy to use, observation sessions). Use para planejar e conduzir testes de usabilidade e pesquisa com usuários e transformar as observações em correções priorizadas e verificáveis (p. ex.: entrevistas com usuários, por que abandonam o fluxo, a interface é fácil de usar, sessões de observação)."
---

# Usability testing and user research

Validate an interface or workflow with real users. See [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for requirements, [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessibility barriers, and [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for production usage metrics.

## Part 1 — Review and planning

1. Define the decision the study supports and its questions, such as whether users can find the cancellation option. Identify audiences, scenarios, and realistic tasks. Phrase tasks without clues that reveal the answer.
2. Match the method to the question. Use moderated tests to understand why, unmoderated tests to measure time and success at scale, interviews for context, and five-second tests for first impressions. Prefer small rounds of five to eight participants per profile and repeat after fixes.
3. Define measures in advance, including task completion, time, errors, alternative paths, and a standard satisfaction question. Recruit by behavior as well as demographics and include assistive technology users.
4. Obtain recording consent and minimize personal data. Use [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) for minors' or sensitive data.

## Part 2 — Conduct, analyze, and fix

1. Pilot the script and clarify ambiguous tasks. Avoid helping during tasks, invite participants to think aloud, and record their actions alongside what they say.
2. Record the task, evidence such as a recording excerpt or quote, participant count, and severity for each issue. Distinguish blockers, delays or recoverable errors, and minor friction.
3. Prioritize issues by severity and frequency. Propose a fix and a resolution criterion for each. Distinguish observations from opinions and make requests into requirements only when there is evidence of need.
4. Implement the highest-impact fixes and repeat the same task with new participants. Compare completion and errors with the previous round.

## Delivery

Deliver the plan and script, task-level measures, prioritized issues and evidence, implemented fixes, retest results, and study limitations such as small samples.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a signup flow with high drop-off, ask five people to create an account and confirm their email. If four cannot find the resend action, move it next to the code field and retest with five new participants to check whether errors decline.

## Related skills

- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for deciding what to build.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for barriers found in testing.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for measuring fixes in production.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) for feedback at scale.

In a partial installation, apply equivalent minimum checks and record open items.
