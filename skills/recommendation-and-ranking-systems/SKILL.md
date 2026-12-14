---
name: recommendation-and-ranking-systems
description: "Use when designing, building, or evaluating recommendation and personalized ranking systems: candidate generation, ranking, cold start, diversity, feedback loops, and offline and online evaluation. Use para projetar, construir ou avaliar sistemas de recomendação e ranqueamento personalizado: geração de candidatos, ranqueamento, partida a frio, diversidade, ciclos de retroalimentação e avaliação offline e online."
---

# Recommendation and ranking systems

This skill covers **recommending items based on behavior and context**. See [application-search-and-relevance](../application-search-and-relevance/SKILL.md) for explicit queries, [machine-learning-development](../machine-learning-development/SKILL.md) for the model lifecycle, [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for experiments, [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for product events, and [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) for vector retrieval.

## Part 1 — Review and planning

1. Define where recommendations appear, business objectives such as conversion, retention, or discovery, and success and guardrail metrics such as complaints, returns, and declining diversity. Define items, users, and signals of interest.
2. Inventory interactions such as views, clicks, purchases, and ratings, as well as catalog attributes, context, data volume and latency, and implicit and explicit signals. Check whether popular items dominate and new items receive no exposure.
3. Choose an approach suited to scale and maturity. Start with rules or popularity by segment. Consider content filtering, matrix factorization, or embeddings for candidate generation and a model for ranking. Compare against the simple baseline.
4. Plan cold starts for new users and items using popularity, content, onboarding questions, or controlled exploration. Account for consent, data minimization, personalization opt-out, stock, age, and eligibility.

In **read-only mode**, deliver findings about an existing recommender as `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Separate candidate generation, ranking, and final rules so each can be measured and tuned. Meet page latency requirements and provide a fallback for service failure.
2. Evaluate offline using time-based splits. Train on past data and test on future data without leakage. Measure precision and recall at K, nDCG, catalog coverage, and diversity.
3. Validate online through a controlled [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) experiment. Track guardrails and longer-term effects alongside immediate clicks.
4. Address feedback loops with exploration, diversity, freshness, and repetition penalties. Log exposures so training can account for position bias.
5. Explain recommendations and let users hide items or switch off personalization. Exclude sensitive categories and check for unequal treatment across groups.
6. Monitor production distribution, coverage, and data drift. Schedule retraining and preserve rollback to the baseline.

## Deliverables

Deliver objectives and metrics, comparisons against the baseline, offline and experiment results, cold-start and privacy handling, monitoring, and limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an online store, compare category popularity with embedding-based candidate retrieval and a ranker. Measure nDCG on the last month's data, run an experiment with 10% of traffic, and monitor diversity and returns as guardrails.

## Related skills

- [application-search-and-relevance](../application-search-and-relevance/SKILL.md) for explicit search queries.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for experimental validation.
- [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) for similarity-based candidate retrieval.

In a partial installation, apply equivalent minimum checks and record pending items.
