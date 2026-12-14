---
name: llm-fine-tuning-and-evaluation
description: "Use when adapting a language model with fine-tuning: deciding whether to fine-tune, building the training dataset, running LoRA or QLoRA, and proving the result with a before-and-after evaluation (e.g. fine-tune Llama or Mistral, train on my own data, LoRA adapter, model forgot what it knew). Use para adaptar um modelo de linguagem com fine-tuning: decidir se vale a pena, montar o dataset, rodar LoRA ou QLoRA e provar o resultado com avaliação antes e depois (p. ex.: ajustar Llama ou Mistral, treinar com meus dados, adaptador LoRA, o modelo esqueceu o que sabia)."
---

# LLM fine-tuning and evaluation

This skill covers **adapting a language model's weights**. Use [machine-learning-development](../machine-learning-development/SKILL.md) for classical models, [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) for prompt-only changes, [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) when the gap is missing knowledge, and [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) for agent behavior.

## Part 1 — Reading and planning

1. Define the target behavior (format, tone, domain skill, tool use, classification) and a measurable acceptance criterion. Confirm that better prompts, few-shot examples, structured outputs, or retrieval do not already meet it. Fine-tune to change behavior or style, not to add facts that change often.
2. Record the base model, its license and permitted use, model size, context length, and hardware or budget. Choose the method: full fine-tuning, LoRA, or QLoRA (a LoRA adapter on a quantized base) when memory is limited, or a provider's managed fine-tuning. Check the training library's current documentation.
3. Audit the data: provenance, usage rights, personal data, duplicates, label noise, and coverage of real requests and edge cases. Remove secrets and personal data before training and record who approved the data.
4. Build the evaluation before training: a held-out set that never enters training, task metrics, a regression set of general abilities and safety behavior the model must keep, and a baseline of the base model with the best prompt. Keep evaluation data out of training by exact and near-duplicate checks.
5. Estimate the cost of data work, training, evaluation, and serving. Decide the success threshold and the rollback plan before the first run.

In **read-only mode**, deliver the assessment as `Severity | Source | Evidence | Applicability/Status | Recommended action` and do not start training.

## Part 2 — Implementation and validation

1. Format examples with the base model's chat or instruction template and train only on the assistant response tokens. Split by source, user, or time to avoid leakage, and version the dataset.
2. Start with a small run on a data sample to verify the loss falls, the template is right, and outputs are sane. Then train with a fixed seed and record hyperparameters (learning rate, epochs, batch size, LoRA rank, alpha, dropout, target modules, quantization), code, library versions, and hardware.
3. Watch training and validation loss. Stop early on overfitting, and prefer fewer epochs and a lower learning rate when the model memorizes examples or degrades.
4. Evaluate base, base with best prompt, and fine-tuned model on the same held-out set, with the same decoding settings. Report task metrics with sample size and uncertainty, quality by cohort, and a manual review of failures. Add a model-based judge only after calibrating it against human labels.
5. Run the regression set to detect forgotten abilities, new refusals or unsafe behavior, format drift, and longer or slower outputs. Compare latency and cost with the base.
6. Store the adapter or merged weights with the dataset version and evaluation report in a registry. Roll out gradually as in [ai-progressive-delivery](../ai-progressive-delivery/SKILL.md) and keep the previous model ready.

## Deliverables

Deliver the decision to fine-tune with the alternatives tried, dataset description and audit, training configuration, before-and-after evaluation tables, regression results, cost and latency comparison, and the rollout and rollback plan.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To make a support assistant answer in a fixed JSON format, first test structured outputs with the base model. If 8% of replies still fail, fine-tune a LoRA adapter on 2,000 reviewed examples, hold out 300 for evaluation, and promote only if valid-JSON rate and answer quality beat the baseline without regressions on the general-ability set.

## Related skills

- [machine-learning-development](../machine-learning-development/SKILL.md) for data splits, training discipline, and monitoring.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) for registering, promoting, and retiring the adapter.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) for evaluation sets and regression gates.
- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for labeling and reviewing training examples.

In a partial installation, apply the equivalent minimum checks and record any pending work.
