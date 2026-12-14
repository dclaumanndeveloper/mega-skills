---
name: outbound-webhook-architecture
description: "Use when a service publishes events to subscriber-managed HTTP endpoints and needs subscription lifecycle, signing, and per-recipient delivery tracking. Use ao projetar ou revisar webhooks de saída."
---

# Outbound webhook architecture

## Part 1 — Reading and diagnosis

1. Identify the publishable events, the owners, the destinations allowed per organization and the minimal payload data. Define the contract version, the event identity, the delivery guarantee and the ordering scope. Distinguish HTTP acknowledgment from the subscriber's business processing.
2. Model subscription registration, verification, activation, change, suspension and revocation. Define who is authorized to change the destination, resend events and rotate keys. Document whether pending events are cancelled or re-approved when the endpoint changes.
3. Define policies for expiry, retention, retries and tracking per recipient. Plan limits so that an unavailable destination does not consume the capacity of the others. In read-only mode, deliver the contracts, the results matrix and the test plan.

## Part 2 — Implementation and validation

1. Persist the delivery intent and link each job to the event identity, the subscription and the destination revision. Use a stable delivery identifier and a distinct identifier per attempt. Reuse `transactional-outbox` when publishing must accompany a business write.
2. Verify control of the endpoint before activating and revalidate the association, scope and current state at dispatch, including for jobs already reserved. Restrict outbound connections to authorized HTTPS destinations. Prevent access to internal networks and infrastructure services using egress controls and validation at the connection point. Block redirects by default. A destination change requires validation and explicit handling of the old deliveries.
3. Sign the bytes actually transmitted per the contract, with key identification and timestamp. Isolate secrets per subscription and keep them out of logs. Plan a verification window for key rotation when authorized coexistence exists. When revoking the subscription, prevent new sends and record attempts that were already in flight.
4. Record result, delay and failure per delivery. Treat a timeout as an uncertain result and keep the delivery identity on retry so the subscriber can deduplicate. Adopt bounded retries per the contract, with progressive backoff and random jitter. For an authorized resend, check the scope, destination and retention again.
5. Test with controlled destinations. Simulate a timeout after receipt, a changed endpoint, a rotated key, revocation with a job already reserved and a slow subscriber while the others receive normally. Verify signature, identifiers, absence of secrets in the logs and the final state per recipient.

Deliver the subscription and delivery contract, the table of attempts and states, the registration and revocation controls and the test results. Use `transactional-inbox` when the scope includes the receiver.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To send events to customer endpoints, sign each delivery, record the result per recipient, resend with progressive backoff and disable endpoints that fail for too long, notifying the owner.

## Related skills

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) to consume webhooks in automation flows.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
