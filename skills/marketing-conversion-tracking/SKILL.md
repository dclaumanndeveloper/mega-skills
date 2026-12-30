---
name: marketing-conversion-tracking
description: "Use when implementing advertising pixels, Google Tag Manager, GA4 imports, Meta Conversions API or TikTok Events API deduplication. Use para configurar pixels de anúncios, GTM, GA4, API de Conversões da Meta e deduplicação de eventos."
---

# Advertising conversion tracking

## Part 1 — Analysis and planning

1. Inventory tags, containers, datasets, server integrations and imported conversion actions. Identify the authoritative paid order or qualified lead event.
2. Specify event name, purpose, trigger, identifier, timestamp, currency, value, destination and retention. Separate test and production IDs.
3. Check consent state before collection and forwarding. Keep secrets on the server. Exclude sensitive data, raw contact details and personal URL parameters.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Implement a versioned data layer and destination mappings in staging. Fire purchase only on confirmation. Persist a stable transaction identifier across retries.
2. Apply each provider’s deduplication contract. For Meta use the same event name and event ID on browser and server. For GA4 use transaction_id and avoid duplicate primary imports.
3. Test grant, refusal, withdrawal, refresh, replay, failed checkout, refund and delayed callbacks. Inspect sanitized payloads in tag previews and test consoles.
4. Reconcile confirmed orders and values with accepted events by destination. Record missing or duplicate events, delay and rollback version before publishing tags.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver an event map, consent matrix, sanitized test evidence, reconciliation and rollback plan.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

## Local check

`python3 scripts/check_events.py`

The local fixture expects one unique event, one duplicate and one blocked event. Verify actual provider receipt separately.

### Example

Validate deduplication between Meta Pixel and Conversions API. For one paid order, send test browser and server events with the same ID. Verify one conversion and no advertising dispatch after refusal where consent is required.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md)
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
