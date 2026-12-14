---
name: ai-system-improvement
description: Use when diagnosing, evaluating, or improving existing AI systems, including LLM assistants, agents, RAG pipelines, and traditional machine learning models. Use também para diagnosticar, avaliar ou melhorar sistemas de IA, LLMs, RAG, agentes e modelos de ML.
---

# AI system improvement

Diagnose current behavior, make evidence-based changes, and deliver a reproducible comparison. Improvements must meet the task objective and quality, cost, latency, and security limits.

**Execution mode.** For reviews and audits, work in read-only mode and deliver a diagnosis and prioritized plan. Change files, CI, deployments, or the environment only when the request explicitly authorizes implementation.

## 1. Establish the baseline

- Identify user tasks, recurring errors, input and output contracts, and operational limits. Before experimenting, define the primary metric, critical segments, and promotion and rollback thresholds.
- Record the code revision, models, prompts, parameters, tools, corpus or datasets, and infrastructure configuration. Build representative success, failure, and edge cases. Hold out independent cases for final evaluation and protect sensitive data.
- Run the current version under recorded conditions. Save evidence, costs, latency, and results by task or cohort. Document sample sizes, variability, and cases requiring human judgment.

## 2. Diagnose and implement

| System | What to investigate and adjust |
| --- | --- |
| LLM | Inspect prompts, context, model, parameters, output format, token usage, and repeated calls. Isolate changes where possible. Check answer quality, tool use, format failures, and behavior when data is missing. |
| RAG | Check whether retrieval finds the right passages and enforces permissions. Verify that cited sources support each material claim. Test chunking, metadata, search, reranking, and context assembly according to the cause. Evaluate missing evidence separately from incorrect answers given adequate evidence. |
| Agents | Inspect steps, tool decisions, state, failures, replay, and external effects. Test permissions, execution limits, untrusted inputs, and safe recovery. Preserve required human authorization. |
| Traditional ML | Use [machine-learning-development](../machine-learning-development/SKILL.md). Investigate data quality, leakage, drift, features, calibration, and thresholds. Compare cohorts and report sample sizes and uncertainty, especially for small groups. |

- Start with the smallest change that addresses the observed cause. Compare candidates under equivalent budgets and conditions. Investigate prompts, context, and retrieval before fine-tuning. Fine-tuning is suited to stable style, format, and behavior. Use it when suitable reviewed examples are separate from the evaluation set and measured gains justify training, versioning, and reevaluation after base-model changes.
- Preserve contracts and integrate changes through the normal entry point. Record diffs, artifact versions, configuration, and rollback procedures.

## 3. Evaluate and deliver

- Run regression checks and the held-out set under comparable configurations. Repeat evaluations for stochastic outputs. Use verifiable criteria and sample-based human review for subjective quality or critical cases. Calibrate LLM judges against human-reviewed examples.
- Compare task success, source quality, errors, cost per completed task, and latency percentiles where available. Report sample sizes, dispersion, and regressions even when the mean improves.
- Deliver the changes and a report covering causes, tested hypotheses, before-and-after results, limits, and decisions by candidate. Record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Promote only when defined criteria are met. For authorized deployment, sample traffic or roll out gradually and monitor rollback thresholds. In a partial installation, use equivalent minimum checks for unavailable related skills and record outstanding or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If RAG citations worsen and cost rises, fix the corpus and evaluation cases. Check whether retrieval already found the correct source. If it did, test context selection and generation using the same documents. Otherwise, test retrieval. Compare citation support, cost, and latency before promotion.

In a partial installation, apply the equivalent minimum checks and record any pending work.
