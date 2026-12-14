---
name: llm-routing-and-fallback
description: "Use when routing LLM requests across models or adding fallback across providers. Use ao selecionar modelos de um provedor ou configurar fallback entre provedores."
---

# Model routing and fallback across providers

## Part 1 — Reading and planning

1. Map the flows, models and existing integrations. For each flow, record requirements for quality, latency, budget, context size, modalities, streaming, tool calls and structured output.
2. Define the eligible targets per flow, including requirements for region, retention and data handling. Compare model versions with representative scenarios and record which fallback sequences preserve the application's contracts.
3. Classify recoverable failures, such as transient unavailability and certain rate limits. Define the total deadline, the maximum attempt budget and the behavior after partial output or an uncertain external effect. For diagnosis requests, deliver the routing matrix and the acceptance criteria.

## Part 2 — Implementation and testing

1. Reuse the adopted gateway or SDK. Apply the eligibility criteria before selection. Within the same provider, choose the model according to the flow's capabilities and metrics. Across providers, adapt differences in messages, streaming events and tool calls and validate the result against the application's contract.
2. Trigger fallback only on the failures the policy provides for. Respect deadlines, attempt limits and the intervals the provider indicates. Treat authentication errors, invalid inputs, safety refusals and out-of-policy destinations as the end of the attempt, without diverting to get around the control.
3. When streaming has already been delivered, preserve the visible state and signal an interruption or an explicit restart to the client. For agents, persist progress and deduplicate external effects. Reconcile executions with an uncertain outcome before repeating an action with an effect.
4. Record the route chosen, the model actually used, the reason for the switch, attempts, latency and usage. Test routing between models, fallback between providers, timeout, rate limit, response incompatibility, data restrictions and deduplication of actions.
5. Deliver the policy, the configuration, the results per scenario and the limitations. Document how to disable a route and restore the previous configuration.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To reduce cost, send simple questions to a smaller model, leave complex ones to the larger one and, if one provider fails, use a second provider, comparing quality on an evaluation set.

## Reference and related skills

- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) for model routing and fallback.
- [local-llm-inference](../local-llm-inference/SKILL.md) for sizing and testing local inference endpoints.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) for metrics and accounting of attempts.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) to validate quality and compatibility.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
