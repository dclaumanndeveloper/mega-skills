---
name: chat-bot-and-messaging-app-development
description: "Use when building or reviewing a bot or app for a chat or messaging platform such as Slack, Microsoft Teams, Discord, Telegram or WhatsApp: events and commands, request signature verification, permissions and installation, rate limits, interactive messages and reliable delivery (e.g. build a Slack bot, slash command, bot stopped receiving events, WhatsApp business integration). Use para criar ou revisar um bot ou aplicativo para uma plataforma de chat ou mensagens, como Slack, Microsoft Teams, Discord, Telegram ou WhatsApp: eventos e comandos, verificação de assinatura das requisições, permissões e instalação, limites de taxa, mensagens interativas e entrega confiável (p. ex.: criar um bot do Slack, comando com barra, bot parou de receber eventos, integração com WhatsApp Business)."
---

# Bots and apps for messaging platforms

## Part 1 — Reading and planning

1. Identify the platform, audience, use cases, and whether the bot acts on other systems. Review the API version, platform policies, and approval requirements for message categories and data use.
2. Map incoming events through HTTP webhooks, persistent connections such as Socket Mode or gateways, or polling. Distinguish short-deadline acknowledgments from deferred processing. List commands, buttons, menus, forms, and subscriptions.
3. Define minimum scopes, single or multiple workspace installation, administrator requirements, and token storage per installation. Document user and conversation data read, retained, or sent to third parties, and the required legal basis or consent.
4. Deliver the design, permissions, event flow, and acceptance criteria. For reviews, stop after the report.

## Part 2 — Implementation and validation

1. Use the platform SDK. Verify signatures and timestamps on signed requests, reject replays, and handle the initial verification challenge according to the platform. Authenticate events before processing them.
2. Acknowledge before the platform deadline and queue slow work. Use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) to record event IDs and prevent duplicate actions when deliveries repeat.
3. Keep installation tokens in a vault as described in [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md). Rotate tokens and revoke them on uninstall. Justify each scope and handle uninstall and data removal under platform and privacy policies.
4. Respect rate limits with an outbound queue, exponential backoff, and rate information in responses. Batch messages where permitted and degrade gracefully. For WhatsApp and other platforms with conversation windows, use approved templates outside the window and honor consent and opt-outs.
5. Provide discoverable commands, help, confirmation for destructive actions, clear errors, and threaded replies where useful. Include alt text and cues beyond color or emoji. For AI assistants, use [conversational-assistant-design](../conversational-assistant-design/SKILL.md) and [agent-prompt-injection-defense](../agent-prompt-injection-defense/SKILL.md) to handle untrusted user text.
6. Use a test workspace or number to verify installation, commands, interactive messages, invalid signatures, duplicate deliveries, rate limits, token revocation, and uninstall. Verify that logs exclude sensitive content and that delivery failures and lag are monitored.
7. Deliver code, manifest, scopes, URLs, test evidence, platform installation and review steps, and known limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For Slack's `/escala` command, verify the request signature, acknowledge within three seconds, and process the lookup in the background. Post the result with `response_url`, deduplicate retries, and request only the command and channel-reading scopes needed.

## Related skills

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) for low-code cross-system workflows.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) for conversation and AI assistant design.
- [outbound-webhook-architecture](../outbound-webhook-architecture/SKILL.md) for webhook publishers.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for duplicate events.
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) for rate limits and queues.

In a partial installation, apply the equivalent minimum checks and record any pending work.
