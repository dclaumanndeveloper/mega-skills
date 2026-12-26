---
name: llm-structured-outputs-and-tool-contracts
description: "Use when designing, implementing, or testing structured JSON responses and agent tool input or output contracts. Use ao definir e validar saídas JSON e contratos de ferramentas de IA."
---

# Structured outputs and contracts for AI tools

For MCP client lifecycle and tool discovery use [mcp-client-and-tool-discovery](../mcp-client-and-tool-discovery/SKILL.md).

## Part 1 — Reading and planning

1. Map the models, SDKs, consumers, tools and existing schemas. For each response or call, identify the fields, types, accepted values, business rules and external effects.
2. Define the source of truth and the contract evolution policy. Distinguish missing fields from null values and record how to handle unknown fields and breaking changes. Check the JSON Schema subset accepted by each model or provider.
3. Plan the behavior for refusal, truncation, invalid output or tool failure. Define which actions require authorization or confirmation and which attempts can be safely repeated. For audit requests, deliver the contract map, the findings and the acceptance criteria.

## Part 2 — Implementation and testing

1. Reuse the project's types, schemas and validators. For JSON responses, use the provider's structured output when supported and validate on the server before consuming. Separate parse failures, schema validation, business rules and explicit provider states. In streaming, wait for the complete object before using it in decisions or actions.
2. For tools, validate the name, arguments and result at the application's boundaries. Obtain identity and permissions from trusted sources. Verify resource, scope and confirmation before executing. Protect sensitive data in the results handed to the model and in the logs.
3. Handle refusal, incomplete output, invalid calls and failures according to the contract. Limit retries and preserve the idempotency of operations with effects. Record the schema version, the model actually used and the failure category with sanitized metadata.
4. Test valid responses, missing or extra fields, wrong types, violations of business rules, refusal, interrupted streaming and supported versions. For tools, test invalid arguments and results, denied access and repetition without a duplicate effect.
5. Deliver the schemas, examples, evidence and migration instructions for the affected consumers. Record the models, versions and scenarios that went unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a tool that creates tickets, define the JSON schema with required fields and allowed values, validate the model's output before executing, handle refusal, truncation and invalid JSON with a bounded retry and require confirmation for the action that changes data.

## Reference and related skills

- [OpenAI — Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) for differences between structured responses and tool calls.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) for approval of actions with effects.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for contract evolution and verification.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
