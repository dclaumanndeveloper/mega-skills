---
name: ml-model-lifecycle-and-registry
description: "Use when managing machine learning models across their lifecycle in production: model registry, versioning and lineage, promotion between environments, retraining policy, monitoring, rollback, and retirement. Use para gerenciar modelos de machine learning ao longo do ciclo de vida em produção: registro de modelos, versões e linhagem, promoção entre ambientes, política de retreino, monitoramento, reversão e aposentadoria."
---

# Machine learning model lifecycle and registry

This skill covers **operating multiple trained models over time**. See [machine-learning-development](../machine-learning-development/SKILL.md) for model development and evaluation, [ai-system-improvement](../ai-system-improvement/SKILL.md) for improving AI systems, [data-lineage-catalog](../data-lineage-catalog/SKILL.md) for data lineage, [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) for versioned prompts, and [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for governance.

## Part 1 — Reading and planning

1. Inventory models in use. Record purpose, owner, production version, training data and code, acceptance metrics, consumers, impact of errors, and where predictions inform decisions. Prioritize models without owners or registry entries.
2. Assess whether the current model can be reproduced from versioned code, data, and configuration. Verify recorded seeds, environments, dependencies, artifact locations, and write permissions.
3. Describe how models reach production today, including manual steps, scripts, or pipelines, approvers, existing checks, and how to restore the previous version.
4. Identify available signals of degradation, including input quality, changes in input and prediction distributions, business metrics, delayed labels, and how often conditions for the task change.

In **read-only mode**, deliver lifecycle findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Adopt a registry with version, artifact, evaluation metrics, training data and code, parameters, environment, stage (experiment, staging, production, or retired), owner, and model card. Record purpose, limits, evaluated populations, and unsuitable uses. Create a data card for each training and evaluation dataset covering source and collection, dates, composition and representation gaps, labels and how they were obtained, license and restrictions, and known limitations.
2. Make promotion repeatable. Require the candidate to outperform the current model on a fixed evaluation set and relevant subgroups, pass input and output contract and performance tests, and receive approval from the risk owner. Record who approved it and why.
3. Roll out gradually using shadow mode, a canary, or an A/B test. Keep the previous version ready to restore and define automatic rollback triggers in advance, such as declining business metrics or rising errors.
4. Define retraining triggers based on a schedule, degradation, or new labeled data. Evaluate candidates against the fixed set before replacement and retain the data used. Prevent feedback loops caused by training on the model's own decisions.
5. Monitor production input quality, feature and prediction drift, latency, cost, and actual quality once labels arrive. Assign alert owners and measure performance by subgroup as well as in aggregate.
6. Schedule retirement. Notify consumers, redirect traffic, keep artifacts and records for the required period, and revoke access. Review the inventory quarterly.

## Deliverables

Deliver the inventory, registry with model cards, promotion criteria and approvals, deployment and rollback plan, retraining policy, monitoring alerts, and retirement procedure.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a churn model retrained monthly, register every version with its source data. Promote only if it outperforms the current model on a fixed set and relevant segments. Run it in shadow mode for one week and keep the previous version available for rollback.

## Related skills

- [machine-learning-development](../machine-learning-development/SKILL.md) for developing and evaluating each model.
- [data-lineage-catalog](../data-lineage-catalog/SKILL.md) for training data lineage.
- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for model approval and risk.
- [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) for the equivalent prompt lifecycle.

In a partial installation, apply the equivalent minimum checks and record any pending work.
