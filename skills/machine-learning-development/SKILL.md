---
name: machine-learning-development
description: Use when creating and training machine learning models, evaluating or improving existing models, or preparing model deployment and production monitoring. Use também para desenvolver, treinar, avaliar, implantar e monitorar modelos de machine learning.
---

# Machine learning model development

Deliver a reproducible pipeline for data preparation, training, evaluation, and inference. For production, include staged deployment, rollback criteria, and monitoring.

## 1. Define the task and identify the stack

- Identify the decision or prediction, unit of analysis, target population, inference time, and cost of errors. Set metrics and acceptance criteria before selecting models. Include cost, latency, and capacity limits where applicable.
- Identify the language, libraries, pipelines, versions, artifact storage, and serving infrastructure. For new projects, choose the simplest library that meets the task and resource constraints.
- For an existing model, recover its version, data, and baseline metrics. Reproduce its behavior in a comparable environment and report results that could not be reproduced.

## 2. Prepare the data

- Verify provenance, usage permissions, schema, quality, duplicates, representativeness, and label coverage. Protect personal data and maintain version traceability while excluding sensitive information from artifacts.
- Split training, validation, and test data to reflect actual use. For temporal prediction, preserve chronological order and allow labels to mature. When generalizing to unseen entities is a goal, keep those entities separate. For recurring predictions, reflect real usage and check dependencies between examples.
- Build features from information available at prediction time, accounting for ingestion delays. Fit imputation, scaling, vocabulary, feature selection, and resampling only on each training split. Hold out the final test set until selection and tuning are complete.

## 3. Train and evaluate

- Start with a simple baseline such as an existing rule, naïve prediction, or linear model. When improving a model, also compare with the production version under identical conditions.
- Record dataset, code, and dependency versions, parameters, seeds, and artifacts. Use validation to select the model, feature versions, and thresholds. Evaluate the final candidate on the held-out set.
- Report task metrics, error costs, and quality by relevant cohort. Include uncertainty or sample size where relevant. Analyze errors and verify latency, resource use, and consistency between training and inference preprocessing.
- Deliver the code, versioned artifact when training was run, evaluation, and inference example. Report measured results and missing steps or data.

## 4. Deploy and monitor

- Prepare the service or batch job according to the project contract. Verify schema, types, missing-data handling, artifact compatibility, and prediction parity. Load artifacts only from trusted sources.
- Test in staging. For authorized production deployments, use shadow mode, canaries, or a gradual rollout as supported. Define promotion and rollback criteria, retain the previous version, and verify it can be restored.
- Monitor failures, latency, volume, input quality, and changes in feature or prediction distributions. Investigate drift. As labels mature, join them to versioned predictions and measure actual quality by period and cohort.
- Define alert routing and reevaluation or retraining criteria. Put each candidate through the same evaluation before promotion.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To predict churn within 30 days, build features available as of prediction time and use cohorts whose 30-day window has closed. Compare the current rule and deployed model on the same cohorts. While recent labels are pending, track failures, latency, and prediction distributions. Measure actual performance once outcomes mature.

## Related skills

- [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) for text models and pipelines.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) for operating multiple models over time.
- [llm-fine-tuning-and-evaluation](../llm-fine-tuning-and-evaluation/SKILL.md) for adapting a language model with LoRA or QLoRA and evaluating before and after.

In a partial installation, apply the equivalent minimum checks and record any pending work.
