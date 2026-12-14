---
name: ai-governance-and-risk-management
description: "Use when classifying the risk of an AI system, documenting models and data, defining human oversight, or setting change-control and accountability rules for AI in production. Use para classificar o risco de sistemas de IA, documentar modelos e dados, definir supervisão humana e regras de mudança e responsabilidade em produção."
---

# AI system governance and risk management

This skill covers the **decisions and documentation** around an AI system. The technical controls are in [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) and [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md), incident response is in [ai-incident-response](../ai-incident-response/SKILL.md) and the legal bases for personal data are in [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md). It does not offer legal advice: point out where legal review is needed.

## Part 1 — Reading and diagnosis

1. Inventory the AI systems in use or planned: purpose, the decision they support, who is affected, model and provider, data sources, level of automation and the owner of each. Include AI embedded in third-party tools and informal uses.
2. Classify the risk of each system by the impact and reversibility of the decision (access to credit, employment, health, education and safety weigh more than content recommendation), use of personal or sensitive data, autonomy and vulnerable groups. Record the criterion used and which applicable regulation needs legal review.
3. Check the existing documentation: purpose and limits of use, training and evaluation data, metrics per subgroup, known limitations, and the version and date of each model and prompt. Compare it with what the system actually does in production.
4. Assess human oversight: who can review, contest or turn off a decision, in how long, with what information and with what authority. Check whether the review is real or merely formal.

In **read-only mode**, deliver the inventory and the findings in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Create a versioned model and system card for each system: purpose, prohibited uses, data, evaluation, limits, residual risks, owner and date of the last review.
2. Define, per risk level, the required controls: evaluation before launch, human review, decision logging, a channel for contesting, quality and bias monitoring and a shutdown criterion.
3. Require formal review to change the model, provider, system prompt, data source or purpose, using [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) and [ai-provider-migration](../ai-provider-migration/SKILL.md) for the technical process.
4. Record decisions and exceptions with date and approver, and define what triggers a reassessment: an incident, a drop in a metric, a regulatory change or a new audience.
5. Validate with a real case: choose a high-risk system, walk through the cycle of classification, documentation, review and shutdown and fix the gaps found.

## Delivery

Deliver the inventory, the classification with its criterion, the cards, the controls required per level, the pending items with owners and the questions that need legal review.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an assistant that pre-selects candidates for job openings, classify it as high risk, document the data and the metrics per group, require human review of every rejection, offer a channel for contesting and reassess on each model change.

## Related skills

- [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) for the technical input and output controls.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) for continuous evaluation with test sets.
- [ai-incident-response](../ai-incident-response/SKILL.md) for containment and investigation when something fails.
- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) for the privacy impact assessment of AI systems.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
