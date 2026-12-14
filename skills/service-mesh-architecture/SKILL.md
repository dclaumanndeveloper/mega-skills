---
name: service-mesh-architecture
description: "Use when evaluating or rolling out a service mesh such as Istio or Linkerd for east-west traffic, workload mTLS and service authorization. Use para avaliar ou implantar uma malha de serviços com mTLS, políticas de tráfego e autorização entre microsserviços."
---

# Service mesh architecture

## Part 1 — Reading and diagnosis

1. Map internal calls by source, destination, protocol, port and workload identity. Identify TLS termination, unmeshed traffic, cross-cluster paths and ownership of routes, certificates and retries.
2. Compare the current architecture with Istio, Linkerd and platform-compatible alternatives. Check available versions for protocol coverage, per-request policies, sidecar or shared proxies, upgrades and operating cost. Justify adopting a mesh or keeping the current design.
3. Baseline throughput, errors, p50/p95/p99 latency, CPU and memory under representative load. Agree on acceptance thresholds and rollback criteria. Separate control plane and data plane costs.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing systems or injecting faults.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. If adoption is justified, version the configuration and start with one service pair in staging. Identify trust anchors, permitted identities and certificate rotation. Verify each connection's actual path.
2. Confirm mTLS at both ends before enforcing strict mode. Default to deny with explicit permissions by identity and destination. Restrict method and route where application-layer enforcement is supported. Keep user authorization in the application.
3. Route a controlled fraction of traffic to the new version. Assign retries to one layer, limit them to operations safe to repeat and respect the overall call deadline. Check persistent connections during draining.
4. Correlate proxy metrics with application traces. Verify context propagation, route errors, policy denials, certificate validity and configuration convergence. Keep secrets out of logs.
5. Test permitted and denied identities, plaintext traffic, certificate renewal, control plane loss and proxy restart in isolation. Compare existing and new connections. Repeat the baseline load and record latency, error and resource deltas.
6. Expand by cohort only within agreed limits. If exceeded, restore compatible prior routes and policies and verify protection before removing proxies.

Deliver the adoption decision, flow diagram, permission matrix, versioned configuration, comparative results and rollback procedure.

### Example

Compare Istio and Linkerd in a service mesh pilot with workload mTLS. Test service authorization by allowing only orders to query inventory and compare p99 latency during certificate rotation.

## Related skills

- [service-discovery-architecture](../service-discovery-architecture/SKILL.md) for endpoint resolution.
- [network-observability-and-diagnostics](../network-observability-and-diagnostics/SKILL.md) for connectivity diagnostics.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
