---
name: ai-agent-action-approval
description: "Use when AI agent actions require human approval before publication, permission changes, production writes, or other sensitive side effects, including in-conversation and asynchronous approval. Use ao implementar aprovação humana para ações de agentes de IA."
---

# Human approval and resumption of AI flows

## Part 1 — Reading and planning

1. Inventory the tools and possible effects, including publishing, production changes, permission changes and batch operations. Identify all execution paths, such as direct calls, queues, resumptions and fallback. Classify which actions can proceed automatically, which require approval and which are outside the agent's scope.
2. Define who can request, approve, execute and revoke per organization, environment, action and resource. Reuse the application's identity and authorization policy. Define validity, separation of duties when applicable and how policy or state changes invalidate an approval. Model requests as pending, approved, refused, revoked or expired and the execution transitions. Map cancellation, unavailability and recovery. In an audit, deliver the matrix and the test plan.
3. Define what the person needs to check before deciding, such as the operation, target, environment, effective parameters, recipients, expected changes and reach. Show the details from the same data that will be executed. Restrict secrets and sensitive data in the interface and in the audit trail.

## Part 2 — Implementation and validation

1. Have the trusted service record an immutable proposal with the action identifier, tool version, organization, environment, target and normalized parameters. Tie the decision to the exact proposal, to the authenticated identity of the approver, to the version of the policy applied and to the expiry. If there are derived parameters, resolve them before requesting approval. Material changes require a new approval. Persist the resumption point. In the conversation, confirm the displayed action with an authenticated control. In a dashboard or queue, restrict who can decide and use notifications to indicate where to record the decision.
2. Apply the check on the path that produces the effect, including in queue workers, resumptions and fallback. Verify the match with the proposal, the validity, the current authorization of the executor and the approver and the relevant preconditions of the resource. Use a conditional operation at the target when the change depends on a specific version of the resource. The decision must come from the approval service, which treats text from the model or the conversation only as content.
3. Reserve the single-use approval and record the execution intent in the same transaction, with a durable identifier. Use the same idempotency key on repeats of the operation when the target offers that feature. After a timeout or partial failure, check the state at the target before repeating. If the outcome remains indeterminate, keep the execution in reconciliation. In audit records, tie the proposal, decision and result together without copying unnecessary sensitive content.
4. Validate the configured channels in a test environment with disposable operations. Cover valid approval, refusal, expiry, revocation, parameter change, loss of permission and a changed version of the target. Test revocation between reservation and execution, two concurrent workers, resumption after a timeout and calls through alternative paths. Confirm that the effect occurs only under the approved conditions, that duplicate operations are not executed twice and that pending states are visible to the owner.

Deliver the matrix of actions and approvals, the implementation or configuration of the flow, the audit trail and the test results and the steps to investigate stuck requests. Use `llm-structured-outputs-and-tool-contracts` for tool contracts and `ai-incident-response` when there are improper effects.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an agent that can publish pages, require human approval with the exact summary of the action, record who approved and when, and test that an expired approval, or one for another action, does not authorize the publication.

## References

- [OpenAI Agents SDK — Human in the Loop](https://openai.github.io/openai-agents-python/human_in_the_loop/) for interruption and resumption.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) and [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for permissions and external effects.

## Related skills

- [multi-agent-engine](../multi-agent-engine/SKILL.md) to coordinate several agents.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
