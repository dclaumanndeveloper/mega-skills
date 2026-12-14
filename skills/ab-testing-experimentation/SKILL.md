---
name: ab-testing-experimentation
description: Use when designing, instrumenting, running authorized A/B tests, or analyzing randomized experiments and their guardrail metrics. Use também para planejar, instrumentar, executar ou analisar testes A/B e experimentos controlados.
---

# Experimentation and A/B testing

Measure the effect of a change with a controlled comparison. Use existing experimentation infrastructure and [feature-flag-management](../feature-flag-management/SKILL.md) for rollout control.

## 1. Plan

- Record the hypothesis, control, variants, eligible population, randomization unit, allocation ratios, and assignment window. Consider interference between users or accounts and group them to preserve the required independence.
- Before launch, define the primary metric and denominator, minimum meaningful effect, sample size, minimum duration, guardrails such as errors and latency, and stopping criteria. Choose a fixed-horizon analysis or a suitable sequential method for interim decisions. Plan for multiple comparisons where applicable.

## 2. Instrument and run

- Implement stable random assignment by experiment and unit. Track assignment and exposure as distinct events with deduplication, version, and authorized identifiers. Record outcomes in the agreed window. Minimize personal data and preserve authorization and isolation across variants.
- In an isolated environment, test both paths, assignment persistence, missing events, duplicates, and isolation between variants. Verify metric availability and use an A/A test if needed to validate instrumentation.
- Start in production only with authorization for the project, audience, percentage, and window. Compare observed and expected allocation and check for data loss and crossover. Pause if discrepancies are material or guardrails are breached. Record the interruption and disable the variant within the authorized scope.

## 3. Analyze and decide

- Check event quality and completeness before estimating effects. Use original assignment for the primary analysis when specified by the design. Include users who did not complete the flow. Treat exploratory segment results as hypotheses.
- Report group sizes, absolute and relative effects, a confidence interval or equivalent uncertainty measure, measurement quality, and guardrail results. Preserve the randomization unit. Assess practical significance and mark the result inconclusive when evidence is insufficient.
- Deliver code or configuration, completed checks, the report, and the proposed decision. Distinguish prepared, started, paused, and completed experiments. Advance or end rollout as authorized and record the final state.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a new checkout, assign each account to a stable variant and measure the proportion of eligible accounts that complete an order within the defined window. Track payment errors and latency. Investigate instrumentation before interpreting an imbalance or collection failure.

## Related skills

- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) for forming hypotheses from exploratory analysis.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) for pricing tests.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) for page and funnel experiments.

In a partial installation, apply equivalent minimum checks for unavailable skills and record out-of-scope or pending items.
