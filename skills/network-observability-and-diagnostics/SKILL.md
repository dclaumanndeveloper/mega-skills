---
name: network-observability-and-diagnostics
description: "Use when diagnosing service-to-service connectivity from workload networks using DNS, TCP, TLS, and application probes. Use para diagnosticar conectividade entre serviços a partir das redes das cargas com sondas DNS, TCP, TLS e de aplicação."
---

# Network observability and diagnostics

## Part 1 — Review and planning

1. Map authorized source workloads, destination service names and ports, DNS resolvers, and intermediaries such as proxies and service mesh gateways. Record regions, clusters, and expected network policies. Identify external probes that can provide a comparison.
2. Define expected DNS resolution, TCP connection, TLS identity, and application response. Record missing coverage and distinguish confirmed failures from skipped downstream stages. In read-only mode, deliver the path map and diagnostic plan.

## Part 2 — Implementation and validation

1. Use authorized probes in representative workload networks with equivalent DNS, egress, and trust settings where feasible. Limit targets, frequency, concurrency and timeouts. Use read-only application checks and keep credentials and payloads out of telemetry. Use [uptime-and-endpoint-monitoring](../uptime-and-endpoint-monitoring/SKILL.md) for external availability.
2. Record success, failure category and latency separately for DNS, connection, TLS negotiation, and application response. Use bounded source and destination labels, distinguish connection reuse from fresh handshakes, and treat absent probes as unknown health. Correlate results with errors and latency from the actual service client.
3. Configure actionable alerts and compare affected and healthy source locations. In staging, reproduce controlled DNS failure for a test dependency while an external endpoint stays reachable. Validate signal classification, routing and recovery. Deliver probe configuration, evidence, and diagnostic steps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Workers in one cluster fail to resolve a dependency while the public API remains reachable. Verify the internal probe reports DNS failure from the affected cluster and leaves unattempted TCP and TLS stages unevaluated.

In a partial installation, use equivalent internal and external checks and record coverage gaps.
