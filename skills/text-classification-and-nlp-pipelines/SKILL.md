---
name: text-classification-and-nlp-pipelines
description: "Use when building or reviewing text classification, entity extraction, topic or sentiment analysis, and other NLP pipelines, choosing between classic models, embeddings, and LLMs, and evaluating them. Use para construir ou revisar classificação de texto, extração de entidades, análise de tópicos ou sentimento e outros pipelines de PLN, escolhendo entre modelos clássicos, embeddings e LLMs, e avaliando-os."
---

# Text classification and NLP pipelines

This skill covers **extracting structure or labels from free text at scale**. See [machine-learning-development](../machine-learning-development/SKILL.md) for the model lifecycle, [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for label quality, [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md) for document fields, [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) for semantic search, and [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for structured LLM outputs.

## Part 1 — Reading and planning

1. Define the decision the text supports, such as routing tickets, detecting spam, or extracting names and amounts. Specify classes or fields, volume, acceptable latency and cost, and the cost of each error. Describe languages and variations such as slang, typos, and mixed-language text.
2. Collect a representative labeled sample and split it into training, validation, and test sets. Prevent leakage through near-duplicates, the same person, or the same conversation. Measure annotator agreement before training.
3. Choose approaches based on cost and task difficulty. Consider rules and dictionaries for fixed patterns, classic TF-IDF models as a baseline, embeddings with a lightweight classifier, fine-tuning a small language model, or prompting an LLM with instructions and examples. Compare against the simple baseline.
4. Plan evaluation with per-class precision, recall, and F1, a confusion matrix, results by language and subgroup, confidence calibration, and a set of difficult cases.
5. Document personal data in text, retention, submission to external providers, and prior anonymization with [data-loss-prevention](../data-loss-prevention/SKILL.md).

## Part 2 — Implementation and validation

1. Use minimal preprocessing for whitespace, Unicode, language handling, and noise. Version it with the model. Preserve meaning-bearing text such as negation.
2. Train and compare approaches on the same data and metrics, measure cost per thousand texts and latency, and choose the simplest option that meets requirements.
3. For LLMs, enforce and validate an output format, use reviewed examples, handle invalid responses, and measure run-to-run variation. Apply a confidence threshold and route uncertain cases to human review.
4. Analyze errors by category, fix causes such as poor labels, ambiguous classes, or missing data, and evaluate on the held-out test set once at the end.
5. Monitor class distributions, declining confidence, vocabulary drift, and human-reviewed samples in production. Maintain retraining and rollback plans.

## Deliverables

Deliver the problem statement and metrics, comparisons with cost and latency, versioned model or prompt, thresholds, human review flow, monitoring, and known limits by language and class.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To route support tickets into six categories, compare TF-IDF with logistic regression, embeddings with a classifier, and an LLM. Choose the lowest-cost option that meets the F1 requirement on rare classes and send low-confidence tickets for review.

## Related skills

- [machine-learning-development](../machine-learning-development/SKILL.md) for training, deployment, and monitoring.
- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for annotation guides and agreement.
- [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) for embeddings and similarity search.

In a partial installation, apply the equivalent minimum checks and record any pending work.
