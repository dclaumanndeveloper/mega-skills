---
name: annotation-and-label-quality
description: "Use when creating, auditing, or improving labeled datasets for machine learning, including annotation guidelines, annotator agreement, quality sampling, and label noise. Use para criar, auditar e melhorar conjuntos de dados rotulados para machine learning: guias de anotação, concordância entre anotadores, amostragem de qualidade e ruído de rótulos."
---

# Annotation and label quality

This skill covers **creating labels and assessing their quality**. See `../machine-learning-development/SKILL.md` for training and evaluation, `../point-in-time-training-data/SKILL.md` for label time cutoffs, and `../data-quality-validation/SKILL.md` for data validation.

## Part 1 — Reading and assessment

1. Define the ML task and the decision supported by labels, including classes or attributes, granularity, ambiguous cases, and an “unknown” class. Identify data sources, personal data, permissions to annotate it, and whether labeling uses internal staff, experts, vendors, or rules and models for pre-annotation.
2. Review the current guidelines, tooling, annotator training, review, disagreement resolution, and label versioning. Record cost and timelines. Check whether the dataset represents the actual distribution, including rare classes and subgroups.
3. Measure inter-annotator agreement using statistics such as kappa or alpha, consistency against a gold set, duplicates with conflicting labels, annotator bias, and signs of label noise such as high-confidence model errors.

In **read-only mode**, deliver the quality assessment and a matrix using `Class or task | Problem | Evidence | Proposed action`. Record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Write and version guidelines with definitions, positive and negative examples, boundary cases, and tie-breaking rules. Run a small pilot, measure agreement, and revise before scaling.
2. Build an expert-reviewed gold set to calibrate and monitor annotators. Assign controlled overlap, adjudicate disagreements, and record the reason for each decision. Treat model pre-annotations as suggestions and measure whether they bias annotators.
3. Minimize and anonymize data before sharing with external annotators. Restrict access, record who annotated each item, and apply `../privacy-rights-and-consent-management/SKILL.md` when personal data is involved. Handle offensive or sensitive content carefully and allow annotators to decline it.
4. Audit labeled samples continuously. Track agreement and correction rates by annotator and class, review high-confidence model errors for label noise, and use human review to correct labels. Version the dataset, log label changes, and keep training, validation, and test sets separate to prevent leakage.
5. Train and evaluate with and without corrections. Measure effects by class and subgroup on data separate from what was used to make corrections. Record final quality, subgroup coverage, and known limitations.

## Deliverables

Deliver the versioned guide, gold set, agreement and quality metrics, label change log, and measured effect on the model. Record classes, languages, and subgroups that still lack coverage.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a ticket classifier, pilot 200 examples with two annotators. Measure agreement by class, rewrite definitions for confusing classes, label the remainder with sampled review, and investigate and correct high-confidence errors before retraining.

## Related skills

- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) for image and video annotation.

In a partial installation, apply the equivalent minimum checks and record any pending work.
