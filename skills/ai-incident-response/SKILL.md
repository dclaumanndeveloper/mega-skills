---
name: ai-incident-response
description: "Use when an AI application in production has unsafe or incorrect outputs, suspected data exposure, unintended tool actions, or unexpected cost spikes. Use na resposta a incidentes em aplicações de IA."
---

# AI application incident response

## Part 1 — Review and diagnosis

1. Notify the incident owner and follow `incident-response` coordination. Record the first and last known signals in UTC, severity, potentially affected users or organizations, and confirmed impact. Distinguish facts from hypotheses. Escalate suspected exposure to security and privacy owners through the authorized channel.
2. Correlate IDs and timestamps for requests, conversations, model versions, prompts, policies, indexes, caches, fallbacks, tools, and tasks. Compare with the last known stable configuration. For cost spikes, check volume, tokens, retries, tool calls, and queues by version or cohort. For suspected unauthorized access, distinguish data retrieved, sent to a provider, displayed, and persisted.
3. Preserve original evidence in restricted storage and keep references in the incident record. Analyze and test with minimized or synthetic samples. Keep prompts, secrets, and customer data out of broad channels. Record telemetry gaps and unresolved facts. When harm is ongoing, perform authorized containment alongside investigation.

## Part 2 — Implementation and validation

1. Contain the affected workflow with the narrowest authorized control that stops the impact, such as disabling a tool, isolating a data source, limiting traffic or spend, or reverting to a compatible stable configuration. Verify coverage across open sessions, leased jobs, old processes, fallback routes, cached responses, and ongoing streams. For tools with side effects, enforce the block at execution time so it also covers already leased jobs. If cross-tenant exposure is possible and scope is unknown, suspend the shared feature until isolation is verified.
2. Reconcile calls with external effects using the operation ID and recorded state in the destination system. Distinguish blocked, completed, and indeterminate actions. Keep indeterminate actions under review before retrying or compensating. Preserve evidence before invalidating caches or deleting derived data. Carry out fixes, compensation, and communications within applicable authorization.
3. Verify the fix in a test environment with synthetic data. Cover permissions for each affected group, expected outcomes, existing sessions, and queued work. Check action state at the destination and recovery in relevant signals such as errors, cost, and tool usage. If telemetry or isolation evidence is insufficient, maintain containment and record pending checks.
4. Use `ai-progressive-delivery` to restore traffic in stages with stop criteria and monitoring by version and cohort. Record the recovery decision, remaining impact, and follow-up actions. Add reproducible cases to `agent-evaluation-and-regression`.

Deliver the timeline, confirmed and estimated scope, actions taken, recovery evidence, and pending actions with owners.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an assistant starts exposing excerpts from another customer's documents, disable the affected data source, preserve records, identify the retrieval-layer cause, and verify the fix with test queries before restoring access.

## Related skills

- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for shutdown criteria and post-incident review.

In a partial installation, apply equivalent minimum checks and record pending items.
