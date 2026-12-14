---
name: uptime-and-endpoint-monitoring
description: "Use when setting up external uptime probes for HTTP APIs, TCP endpoints, or TLS certificates. Use para configurar checagens externas de uptime para APIs HTTP, endpoints TCP ou certificados TLS."
---

# Uptime and endpoint monitoring

## Part 1 — Review and planning

Inventory authorized endpoints, regions, expected response semantics, certificates, owners and uptime objectives. Choose reliable external probe locations. In read-only mode, deliver the probe matrix and alerting plan.

## Part 2 — Implementation and validation

1. Configure bounded frequency and timeouts for HTTP, TCP and TLS. Assert expected HTTP status and a safe response predicate when required. Validate hostname and trust chain and alert before certificate expiry. Use scoped test credentials only when needed and avoid state-changing checks unless authorized.
2. Classify failures by DNS, connection, TLS or response. Compare independent regions to distinguish confirmed outages, localized failures and probe failures. Treat missing runs as unknown and define maintenance and recovery behavior.
3. Test controlled failures and recovery without disrupting production. Verify regional signals, uptime calculation, certificate alerts and incident routing. Deliver probe configuration, runbook and validation evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Probe a public API from two regions and verify that a probe outage and a failing API result in distinct alerts.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.

See [network-observability-and-diagnostics](../network-observability-and-diagnostics/SKILL.md).
