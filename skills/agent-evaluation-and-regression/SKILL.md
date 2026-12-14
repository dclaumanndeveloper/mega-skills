---
name: agent-evaluation-and-regression
description: "Use when evaluating or regression-testing coding, customer support, or automation agents. Use ao avaliar agentes de programação, atendimento e automação e comparar versões."
---

# Evaluation and regression testing for AI agents

## Part 1 — Reading and planning

1. Read the objectives, prompts, tools, contracts and existing evaluations. Identify the model, version, configuration, permissions and environments. Choose representative tasks, including frequent cases, limits and integration failures.
2. For programming, define verifiable requirements in fixed repositories and base revisions. For customer support, define grounded answers, access limits and escalation criteria. For automation, define the expected end states, confirmations and permitted effects.
3. For each scenario, describe the input, initial state, expected result and evaluation method. Separate completion, quality, tool use, cost and time. Define regression criteria, the number of repetitions and the handling of infrastructure failures. Keep evaluation cases separate from the ones used to tune the agent.
4. For diagnosis requests, deliver the coverage inventory, the gaps and the evaluation plan.

## Part 2 — Implementation and testing

1. Prepare versioned scenarios with fictitious or sanitized data, isolated state per run and simulated integrations when there are external effects. Record model and tool versions and relevant parameters.
2. In programming, validate the diff, the behavior and the project's tests. In customer support, check accuracy, grounding and routing. In automation, check the end state, the confirmations and the record of effects, including on failures or retries.
3. Prioritize deterministic checks. When using model-based evaluation (LLM as judge), prefer a judge different from the model being evaluated, use binary criteria or scales anchored in examples, shuffle the order of answers to reduce position bias, measure agreement with human raters on a sample and recalibrate when the rubric or the judge changes. Apply a versioned rubric and check a sample against human judgment or reference examples. Record disagreements and protect sensitive data in the evidence.
4. Compare the baseline and the candidate on the same cases and under the same conditions. Repeat runs, show variation and results per scenario and treat infrastructure failures separately. In CI, use a stable set for PRs and reserve broader evaluations for periodic runs when needed.
5. Deliver the scenarios, configuration, results and reproducible regression examples. State which criteria were met and which conditions went unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a customer-support agent that started escalating too many tickets after a prompt change, assemble 40 anonymized real conversations, run the old and new versions three times each, compare correct resolution, tool use and cost per scenario and block the merge if the rate of improper escalation rises above the defined limit.

## Reference and related skills

- [Anthropic Skills — Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) for the cycle of creating cases, evaluating and refining.
- [ai-context-engineering](../ai-context-engineering/SKILL.md) for selecting source excerpts per coding task.
- [skill-behavioral-testing](../skill-behavioral-testing/SKILL.md)
- [ai-system-improvement](../ai-system-improvement/SKILL.md) to apply improvements based on the results.
- [agent-project-onboarding](../agent-project-onboarding/SKILL.md) to prepare repositories used by programming agents.
- [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) to version and publish prompts.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
