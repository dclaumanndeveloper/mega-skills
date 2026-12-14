---
name: llm-output-safety-guardrails
description: "Use when adding or auditing input and output safeguards for LLM applications, including personal data in prompts, disallowed content, refusal behavior, and per-tenant policy. Use para projetar e validar proteções de entrada e saída em aplicações com LLM: dados pessoais em prompts, conteúdo proibido, recusas e políticas por tenant."
---

# Input and output safeguards in LLM applications

This skill covers the **content** going into and out of the model. Prompt injection and tool authorization are in `../agent-prompt-injection-defense/SKILL.md` and response formats in `../llm-structured-outputs-and-tool-contracts/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Map the full flow: user inputs, retrieved context, memory, the model call, post-processing, streaming, cache and the response's destination. Record where there is personal data, secrets and content from other tenants, and which providers receive each piece of data.
2. Define the product policy with the owners: categories of prohibited or restricted content, target audience, languages, refusal behavior, legitimate exceptions (for example, informational medical content) and differences per tenant or plan. Record who approves policy changes.
3. Inspect the existing controls: filters before and after the model, redaction of personal data, size limits, refusal messages, logging of decisions and human review. Identify paths that bypass the filters, such as streaming, cached responses, tools, fallback to another model and outputs rendered as HTML or Markdown.

In **read-only mode**, deliver the matrix `point in the flow | risk | existing control | gap` and record the findings in `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Apply the controls in layers and outside the model, in the application code. Minimize and redact personal data before sending it to the provider, classify input and output with rules and classifiers, and treat the classifier as an error-prone signal, with the final decision and action set by policy.
2. Apply output verification before delivering it, including in streaming, with buffering or safe cut points. Ensure that cached and fallback responses go through the same filter and that the output is encoded for the display context.
3. Design the refusal and the degradation: a useful, non-revealing message, a safe alternative when there is one and escalation to human review in high-risk cases. Record decisions with category, policy version and request identifier, without keeping sensitive content longer than needed.
4. Evaluate with a versioned, synthetic set that includes prohibited cases, legitimate cases close to the boundary, different languages and adversarial inputs. Measure separately the prohibited content blocked and the legitimate content refused improperly, per category and per tenant, and use `../agent-evaluation-and-regression/SKILL.md` to repeat the evaluation when the model, prompt or policy changes.
5. Roll out in stages with `../ai-progressive-delivery/SKILL.md`, with an observation mode before blocking and a defined rollback. Monitor improper refusals, blocks, latency, cost and complaints. Route incidents to `../ai-incident-response/SKILL.md`.

## Delivery

Deliver the versioned policy, the controls and their points of application, the evaluation set, the metrics for blocking and improper refusal and the rollout and rollback plan. Record the categories, languages and paths not yet covered. This skill does not replace the decision of the legal or compliance owner about the policy.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a customer-support assistant, redact tax IDs and emails before sending the prompt to the provider, check the response before displaying it and use the same check on cached responses. Compare, on a synthetic set, the correct blocks and the improper refusals before enabling blocking.

## Related skills

- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for risk classification, documentation and human oversight.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
