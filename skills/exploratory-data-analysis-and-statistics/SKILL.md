---
name: exploratory-data-analysis-and-statistics
description: "Use when exploring a dataset to answer a question: profiling data, forming and testing hypotheses, choosing statistical methods, quantifying uncertainty, and reporting reproducible findings in notebooks or scripts (e.g. explore a dataset, statistical significance, hypothesis tests, confidence intervals in a notebook). Use para explorar um conjunto de dados e responder a uma pergunta: perfil dos dados, hipóteses, escolha de métodos estatísticos, incerteza e relatório reprodutível em notebooks ou scripts (p. ex.: explorar um conjunto de dados, significância estatística, testes de hipótese, intervalos de confiança em notebook)."
---

# Exploratory data analysis and statistics

This skill covers **answering questions with existing data**. Controlled experiments are in [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), data quality and validation in [data-quality-validation](../data-quality-validation/SKILL.md), charts and dashboards in [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md), reproducible sampling in [reproducible-data-sampling](../reproducible-data-sampling/SKILL.md) and predictive models in [machine-learning-development](../machine-learning-development/SKILL.md).

For public-interest reporting with traceable data and calculations, use [data-journalism-and-investigative-reporting](../data-journalism-and-investigative-reporting/SKILL.md).

To select studies and synthesize evidence in a systematic review, use [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md).

## Part 1 — Reading and planning

1. Rewrite the question in a verifiable form ("does the discount increase repurchase within 90 days?") and record the decision the answer supports, the population of interest, the period and what a useful answer would be. Note what is already believed so you can recognize confirmation bias.
2. Describe the origin of the data: how it was collected, who is included and who is left out, the definition of each field, changes in definition over time, timezone, units and level of aggregation. Use [data-quality-validation](../data-quality-validation/SKILL.md) to validate what is critical.
3. Profile the data before any test: size, types, missing values and how they are represented, duplicates, impossible values, distributions, outliers and relationships between variables. Record each cleaning decision with its reason and impact.
4. List the hypotheses before looking at the results, and the method for each (group comparison, association, trend). Define the significance level, the effect size that is relevant to the business and how many comparisons will be made, to control the risk of finding patterns by chance.

## Part 2 — Implementation and validation

1. Work in a versioned notebook or script, with the random seed, library versions and source data recorded, so that someone else can reproduce the result from start to finish.
2. Choose the method by data type and question, checking the assumptions: tests for proportions or means, non-parametric methods when the distribution is skewed, regression to control for variables, and time-series analysis when there is ordering in time. Prefer confidence intervals and effect sizes to an isolated p-value.
3. Adjust for multiple comparisons and separate exploratory analysis (which generates hypotheses) from confirmatory analysis (which tests hypotheses defined beforehand). Results found by free exploration need to be confirmed on other data.
4. Be suspicious of causality: correlation does not imply causation. Look for confounding variables, selection bias, survivorship bias and Simpson's paradox (the trend reverses when split by group). When the decision requires a cause, propose an experiment or a quasi-experimental design.
5. Communicate clearly: the answer first, the effect size with the uncertainty, the limitations, what was not analyzed and one chart per idea, according to [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md). Avoid language stronger than the evidence.
6. Review the result with a colleague or with a second method (a robustness check) before presenting, and keep the notebook with the conclusion and the data used.

## Delivery

Deliver the question and the decision supported, the description and cleaning of the data, the hypotheses and methods, the results with intervals and effect size, the limitations, the reproducible notebook or script and the recommended next analyses.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To find out whether a discount increases repurchase, define the 90-day window, clean duplicates and canceled orders while recording the impact, compare the groups with a confidence interval for the effect, check whether customers who received the discount already bought more before and conclude with the caveat that only an experiment proves the cause.

## Related skills

- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) to prove causality with an experiment.
- [data-quality-validation](../data-quality-validation/SKILL.md) to validate the data before analyzing.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) to communicate the results with honest charts.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
