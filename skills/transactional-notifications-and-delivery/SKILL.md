---
name: transactional-notifications-and-delivery
description: "Use when designing or implementing transactional email, push notifications, and in-app notification delivery. Use ao planejar ou implementar notificações transacionais e acompanhar sua entrega."
---

# Transactional notifications and multichannel delivery

To prepare accessible CAP public warnings and test their lifecycle, use [accessible-emergency-alert-production](../accessible-emergency-alert-production/SKILL.md).

## Part 1 — Reading and planning

1. Review business events, queues, provider integrations, and user preferences. Map event, recipient, channel, language, expiry, and send rules per notification.
2. Classify essential and preference-dependent messages. Define behavior for invalid addresses, revoked tokens, shared devices, account changes, and channel fallback.
3. Document observable states by channel, such as pending, provider acceptance, confirmed delivery where available, rejection, and in-app read status. Set delay, duplicate, and recovery criteria.
4. Deliver the event and channel matrix, gaps, and implementation plan. Stop after the report for audits.

## Part 2 — Implementation and testing

1. Reuse established queues and models. Persist notification events atomically with business changes when required. Use stable keys per event, recipient, and channel and apply eligibility before sending.
2. Version templates and validate variables, language, and fallback. Use simple table layouts, inline styles, widths up to about 600 pixels, alt text, and a plain-text alternative for HTML email. Test major clients, dark mode, and blocked images. Minimize personal data in content, logs, and OS previews. Scope and expire action links appropriately.
3. Authenticate email sender domains with SPF, DKIM, and DMARC according to the provider. Track permanent bounces and complaints. For push, associate tokens with account and device, expire and remove invalid tokens. Persist in-app notifications and scope reads and read-status updates to the recipient.
4. Retry recoverable errors within message expiry. After uncertain timeouts, reuse supported provider keys or reconcile first. Authenticate callbacks, deduplicate events, and preserve valid transitions when delivery order changes.
5. For inbound email, verify sender authenticity and unique-address routing. Bound message and attachment size, scan attachments, ignore quoted history, extract inert text, deduplicate by message ID, and avoid automated loops through existing channels. Use sandbox or fake providers to test acceptance, rejection, timeout, replay, preference changes before sending, token expiry, account changes, and read isolation.
6. Deliver changes, test evidence, and troubleshooting procedures. Monitor queue delay, failures by channel, permanent rejections, and uncertain outcomes.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Send order confirmation through a provider with an authenticated domain. Track bounces and complaints, deduplicate messages, and offer an in-app notification as an alternative.

## Related skills

- [transactional-outbox](../transactional-outbox/SKILL.md) for atomic business-event persistence.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for retries and uncertain results.
- [email-domain-authentication](../email-domain-authentication/SKILL.md) for SPF, DKIM, and DMARC.
- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) for bulk marketing campaigns.

In a partial installation, apply the equivalent minimum checks and record any pending work.
