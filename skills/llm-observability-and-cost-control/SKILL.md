---
name: llm-observability-and-cost-control
description: "Use when instrumenting or auditing LLM calls, agent runs, or RAG pipelines for latency, errors, token usage, and cost. Use ao medir e controlar custos e desempenho em aplicações de IA."
---

# Observability and cost control for AI applications

## Part 1 — Reading and diagnosis

1. Read the model integration, the gateway, the tools, the RAG pipelines and the existing telemetry. Map direct calls, streaming, document retrieval, tools, retries and provider switching.
2. Define metrics per flow, environment and model, including latency, time to first response when applicable, errors, tokens and cost. Identify which data comes from the provider and which are estimates. Record the price table, its effective date and the billed units.
3. Identify sensitive data in prompts, responses, documents, arguments and logs. Define allowed metadata, retention and access to the telemetry. Set budgets, alert criteria and the expected action when they are exceeded.
4. For audit requests, deliver the baseline measurement, the gaps with evidence and the instrumentation plan.

## Part 2 — Implementation and testing

1. Reuse the existing SDK, gateway or observability infrastructure. For direct calls, record the provider, the model actually used, duration, result and reported usage. In agent and RAG flows, tie retrieval, inference and tools to the execution trace.
2. Count logical requests and billable attempts separately. Record fallback, failure and cancellation, including in streaming. When the provider does not report usage, mark the value as unavailable or estimated according to the evidence. Reconcile samples with the provider's billing and record differences in period or coverage.
3. Keep sensitive content out of the default collection. Use low-cardinality attributes for metrics and limit user identification to what is necessary and permitted. Separate trace sampling from usage accounting to avoid underestimating costs.
4. Configure budget dashboards and alerts, with owners and a defined action. When there is a mandatory limit, consider concurrency, accounting delay and the behavior when the check is unavailable. Validate the flow's degradation with the adopted policy.
5. Test success, retry, fallback, cancellation, missing usage metrics and data filtering. For agents and RAG, check the correlation across steps and that the cost adds up without duplication. Deliver the results, dashboards or configuration and observed limits.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To understand why the cost went up, record tokens, latency and errors per route, group by prompt version, identify the most expensive call and set a budget with an alert.

## Reference and related skills

- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) for observability and usage tracking per model.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) to evaluate quality together with cost and latency.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) for retrieval and cited answers.
- [llm-caching-and-invalidation](../llm-caching-and-invalidation/SKILL.md) to reduce cost with LLM caching.
- [llm-routing-and-fallback](../llm-routing-and-fallback/SKILL.md) to route between models with fallback.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
