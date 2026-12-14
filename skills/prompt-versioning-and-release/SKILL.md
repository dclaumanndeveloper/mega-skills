---
name: prompt-versioning-and-release
description: "Use when versioning, validating, releasing, or rolling back prompts for direct LLM calls, agents, and RAG pipelines. Use ao versionar e publicar prompts de aplicações, agentes e pipelines RAG."
---

# Prompt versioning and safe release

## Part 1 — Reading and planning

1. Inventory prompts, messages, templates and points of use. Record required and optional variables, output formats, supported models and consumers. For agents and RAG, include per-step instructions, tool contracts and the format of the retrieved context.
2. Identify the source of truth, the environments, the active version and those responsible for publishing. Define how to select a version, pin it per execution and preserve compatibility with conversations or tasks already started.
3. Choose evaluation scenarios and criteria for advancing and rolling back. Include quality, format adherence, tool calls, latency and cost according to the flow. For audit requests, deliver the inventory, the gaps and the plan.

## Part 2 — Implementation and testing

1. Reuse the existing prompt repository or registry. Publish immutable revisions and move references per environment after validation. Record the prompt version, model and relevant configuration in the telemetry, with variables and sensitive content protected.
2. For direct calls, validate variables, input limits and the output schema. For agents and RAG, test the composition of the steps, the tools' parameters and the grounding of the answers. Preserve server-side permissions during the prompt change.
3. Compare the active and candidate versions on the same cases, data and configurations. Test incomplete inputs, tool failure, insufficient sources and compatibility with supported models and consumers.
4. Validate gradual promotion in staging. Use the pinned version throughout each execution and keep the previous one available. Test reverting the reference and verify the handling of cache and sessions in progress. Promote to production when the task authorizes it.
5. Deliver the versions, evaluation evidence and promotion and rollback instructions. Record the scenarios and environments that went unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When changing an assistant's prompt, version it with its parameters, validate it on an evaluation set, publish it to a share of traffic and keep the previous version for immediate rollback.

## Related skills

- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) to compare versions with reproducible evaluations.
- [progressive-delivery](../progressive-delivery/SKILL.md) for gradual promotion criteria.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) to validate the use of documents and citations.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) for the equivalent lifecycle in ML models.
- [llm-fine-tuning-and-evaluation](../llm-fine-tuning-and-evaluation/SKILL.md) for when prompt changes are not enough and the model weights must be adapted.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
