---
name: engineering-okrs-and-one-on-ones
description: "Use when managing an engineering team's goals and people: writing measurable OKRs, tracking progress, running one-on-ones, giving feedback, and supporting growth and workload (e.g. set quarterly OKRs for the team, 1:1 agenda, OKRs that are only task lists, how to give feedback, a report seems disengaged). Use para gerir metas e pessoas de um time de engenharia: escrever OKRs mensuráveis, acompanhar o progresso, conduzir 1:1, dar feedback e apoiar crescimento e carga de trabalho (p. ex.: definir OKRs trimestrais do time, pauta de 1:1, OKRs que são só listas de tarefas, como dar feedback, pessoa do time desmotivada)."
---

# Engineering OKRs and one-on-ones

This skill covers **team goals and the regular conversation with each person**. Use [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) for delivery metrics, [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) for what to build, [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) for hiring, and [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) for new joiners. It does not replace HR or legal guidance on performance and employment matters.

## Part 1 — Reading and planning

1. Read the company and product goals, the previous period's OKRs and results, the roadmap, and the team's capacity, including planned leave and operational load. Identify the few outcomes that matter most this period.
2. Draft two to four objectives that are qualitative, ambitious, and understandable outside the team. Give each two to four key results that measure an outcome with a baseline, a target, and a deadline (for example "p95 checkout latency from 1.8 s to 1.0 s"). Reject key results that are tasks or deliverables ("migrate to X").
3. Check alignment with the level above and with neighboring teams, and name dependencies and owners. Use delivery metrics as evidence of outcomes, never as targets for ranking individuals. Keep OKRs separate from individual compensation and performance reviews.
4. Agree the scoring method (for example a 0 to 1 scale with a target of about 0.7 for stretch goals, plus a confidence level) and the review cadence.
5. Plan one-on-ones: a recurring slot of 30 to 60 minutes (weekly or every two weeks), a shared agenda document owned by the report, and a place for private notes with restricted access.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and do not change tracking tools or contact people.

## Part 2 — Implementation and validation

1. Publish the OKRs with owners, baselines, and a visible tracker. Review progress and confidence every week or two in the team's existing meeting, and flag at-risk key results early instead of at quarter end.
2. In each one-on-one, let the report set the agenda first. Cover workload and blockers, feedback both ways, growth and career goals, and wellbeing. Do not use the time for status updates that a tracker or standup already provides.
3. Give feedback soon after the event, specific and based on observed behavior and its impact, with a clear request for the next step. Recognize good work in public and raise concerns in private. Record agreed actions and follow up at the next meeting.
4. Keep a growth plan per person with a few goals, support needed, and review points. Use the notes to prepare performance reviews and avoid surprises. Escalate suspected harassment, health, or legal issues to HR rather than handling them alone.
5. At period end, score each key result with evidence, write what was learned, retire or carry over objectives deliberately, and gather the team's view of the process. Check that the number of goals stayed small and that they changed decisions.
6. Treat one-on-one notes as confidential personal data. Share only what the person agreed to share and retain it for a defined period.

## Deliverables

Deliver the OKR document with baselines, targets, owners, and scoring method, the tracker and review cadence, the one-on-one format with an agenda template and note-handling rules, and the end-of-period review with lessons.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a platform team, replace "migrate the CI to the new runner" with the objective "Make builds fast and trustworthy" and key results "median CI time from 18 to 8 minutes" and "flaky-test failures from 12% to under 3% of runs". Review them every two weeks and use the weekly one-on-one to remove each person's blockers.

## Related skills

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) for outcome evidence and retrospectives.
- [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) for choosing what the goals cover.
- [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) for growing the team.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) for new joiners' first goals.

In a partial installation, apply the equivalent minimum checks and record any pending work.
