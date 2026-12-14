---
name: workflow-automation-and-integrations
description: "Use when automating business or technical workflows across systems with low-code tools (such as n8n, Zapier, or Make) or integration scripts: triggers, data mapping, error handling, retries, credentials, and monitoring. Use para automatizar fluxos de trabalho entre sistemas com ferramentas low-code (como n8n, Zapier ou Make) ou scripts de integração: gatilhos, mapeamento de dados, tratamento de erros, novas tentativas, credenciais e monitoramento."
---

# Workflow automation and cross-system integrations

This skill covers **connecting systems through automated workflows**, often without building a full application. See [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for in-app jobs, [outbound-webhook-architecture](../outbound-webhook-architecture/SKILL.md) for product webhooks, [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md) for command-line scripts, [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for safe retries, and [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) for credentials.

## Part 1 — Reading and planning

1. Map the current process end to end. Record its trigger (event, schedule, or manual request), systems, data, decisions, exceptions, current owners, volume, and cost of errors. Clarify poorly defined processes before automating stable, recurring work.
2. Choose tooling based on requirements. Use low-code when the flow is linear and connectors exist, and code for complex logic, high volume, or tighter control. Verify execution limits, cost per operation, hosting, and retention.
3. Map each system's fields, formats, identifiers, API rate limits, pagination, and personal data. Define how to handle empty fields or unexpected formats.
4. Plan failure handling before building. Consider outages, incomplete responses, duplicate events, and failures after an earlier step has committed a write.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` without modifying the project.

## Part 2 — Implementation and validation

1. Build small, named steps with a reliable trigger, such as a signature-verified webhook or polling with a cursor. Keep logic explicit.
2. Make each step idempotent. Use a unique event key, check for existing records before creating them, and support reruns without duplicate effects as described in [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
3. Handle errors explicitly. Retry only transient failures with backoff, queue failed items for review, and alert an owner who can act. Validate input and reject data outside the contract.
4. Use the platform vault or a secrets manager with minimal scopes, one service account per integration, and planned rotation. Keep secrets out of workflow text fields and shared exports.
5. Version the workflow through repository exports and change notes. Test in isolation with synthetic data and point integrations at test systems before enabling production.
6. Monitor successes, failures, lag, volume, and cost. Assign an owner and alert on failure. Reconcile outcomes across systems periodically to catch discrepancies that silent failures can hide.

## Deliverables

Deliver the flow design with trigger, data mapping, and failure handling, versioned configuration, credential plan, synthetic-data tests, monitoring and alerts, and the replay and shutdown procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To create a tracker task for every paid order, verify webhook signatures and use one stable key per order. Add retries with backoff, a failure queue with alerts, and a daily reconciliation of orders and tasks.

## Related skills

- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for scheduled jobs within an application.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for retries and cross-system reconciliation.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) for integration credential storage.
- [chat-bot-and-messaging-app-development](../chat-bot-and-messaging-app-development/SKILL.md) for messaging bots and apps.

In a partial installation, apply the equivalent minimum checks and record any pending work.
