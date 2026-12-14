---
name: llm-caching-and-invalidation
description: "Use when implementing or auditing provider prompt-prefix caching or application-level LLM response caching. Use ao reduzir custo e latência de chamadas a modelos com cache e invalidação."
---

# Caching AI model calls and responses

## Part 1 — Reading and planning

1. Map repeated calls, models, providers, prompt versions, parameters, retrieved data, and permissions. Measure baseline latency, token usage, and cost.
2. Verify how the provider identifies reusable prefixes and which scope, retention, and pricing rules apply. For response caching, define which operations may reuse results and how fresh they must be.
3. Identify events that require invalidation, including changes to models, prompts, schemas, sources, and access. For audits, deliver the flow map, risks, and success criteria.

## Part 2 — Implementation and testing

1. For prefix caching, keep common instructions and schemas stable ahead of variable data while preserving the workflow's order and meaning. Use documented provider options and record cached tokens where available.
2. For response caching, reuse application storage. Derive keys from the input and relevant versions of the model, prompt, configuration, contract, and sources. Scope entries to accounts or users according to policy. Keep plaintext sensitive inputs out of keys and logs.
3. Recheck authorization before returning cached responses. When access or source data changes, invalidate dependent entries or verify versions and associations against a current source. Treat uncertain validity as a cache miss. Set expiration and exclude failed or incomplete responses and outcomes of externally state-changing actions.
4. Test hits, misses, expiration, version changes, document updates and deletions, and access revocation. Exercise concurrent requests when the implementation deduplicates in-flight calls. Compare latency, cost, and quality on the same inputs and track provider hits separately from application hits.
5. Deliver the policy, evidence, and limitations by workflow. Document how to invalidate or disable caching.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an assistant with a long fixed prompt, put the stable prefix first to benefit from provider caching. Invalidate cached responses when the prompt or knowledge base changes.

## Reference and related skills

- [OpenAI — Prompt Caching](https://platform.openai.com/docs/guides/prompt-caching) for prefix caching and usage metrics.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) for measuring latency and cost.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) for versioning sources and preserving access controls.

In a partial installation, apply the equivalent minimum checks and record any pending work.
