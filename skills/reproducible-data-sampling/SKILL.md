---
name: reproducible-data-sampling
description: "Use when a data audit or validation requires a reproducible sample, coverage of rare groups, or a population estimate with uncertainty. Use ao planejar e validar amostragem de dados."
---

# Reproducible sampling for data audits

## Part 1 — Reading and assessment

1. Define the question, population, unit of analysis, and period. Distinguish orders from line items and people from events. Identify the dataset version, exclusions, duplicates, missing data, and units clustered by a shared source.
2. Choose random, stratified, or cluster sampling as appropriate. For estimates, define inclusion probabilities, target precision, confidence level, and sample size. For known anomalies, use targeted selection and limit conclusions to selected cases.
3. Define population and sample sizes by stratum, including rare groups. Analyze groups separately from the overall population estimate. Document coverage or nonresponse limitations. In read-only mode, deliver the design, assumptions, and execution plan.

## Part 2 — Implementation and validation

1. Sample from a pinned snapshot or version using a deterministic method with a seed or stable-key hash, as supported by the tooling. Record filters, key, tie-breaker, seed, method, version, and counts. Restrict manifest access and select only necessary fields.
2. Verify unit uniqueness, coverage, and distribution across strata. Rerun with the same settings and verify the same units. Test undersized strata, duplicate records, missing keys, and changes in read order.
3. For probability estimates, weight observations consistently with inclusion probabilities. For simple random sampling within each stratum, divide stratum population size by stratum sample size. Estimate uncertainty using methods that account for strata, clusters, and sampling fractions where relevant. Limit population inference to probability samples.
4. Validate with a small dataset with a known result. Verify that oversampling rare groups does not skew the global estimate. When orders are the unit but selection starts from line items, check that larger orders do not receive disproportionate inclusion probability. Use `data-quality-validation` for the rules under audit and report inference limitations.

Deliver the design, reproducible manifest, coverage, weights, estimates, and limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To audit two million transactions, define the population and period, draw a stratified sample using a recorded seed, include rare groups by stratum, calculate a confidence interval for the error rate, and save the selected IDs so someone else can reproduce the sample.
