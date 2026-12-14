---
name: service-discovery-architecture
description: "Use when service clients need to discover runtime destinations or keep routes current during instance replacement, scaling, or resolver failures. Use ao projetar ou revisar a descoberta de serviços em execução."
---

# Runtime service discovery

## Part 1 — Review and diagnosis

1. Trace a client from the logical service name to the connection it uses in production. Identify the source of truth for destinations, such as platform DNS, a registry, or a proxy. Map where resolution, instance selection, caching, and connection pooling occur. Include APIs, workers, gRPC, and long-lived connections where applicable.
2. Record how destinations enter and leave rotation. Measure propagation with positive and negative TTLs, runtime caching, query frequency, and connection lifetime in mind. Set acceptable discovery and removal delays. Document how readiness and graceful shutdown affect those limits.
3. Define behavior when no destinations are ready, the resolver is unavailable, or records expire. If previously known destinations may be used temporarily, bound their age and scope and preserve identity and authorization requirements. For read-only requests, deliver the map, gaps, and validation plan.

## Part 2 — Implementation and validation

1. Reuse native platform discovery when it meets requirements. Configure clients with logical names in the correct scope. Verify service identity and TLS independently of resolved addresses. Configure clients or proxies to track changes with bounded lookup rates and waiting times, including refresh of pools and persistent channels. Test connection lifetime separately from TTL and spread retries over time to avoid reconnection spikes.
2. Add destinations after they become ready. When removing an instance, verify when clients stop sending new calls, including over open connections. Drain in-flight calls within a defined deadline. For long-lived flows that need to resume, verify the protocol or application resume mechanism. Retry operations with side effects only with idempotency guarantees or after reconciliation.
3. Test in a disposable environment through the actual client. Replace instances and simulate stale positive and negative caches, delayed removal, resolver failure, and no ready destinations. Include a persistent gRPC channel where applicable. Check where new and existing calls go, how long convergence takes, and whether the client rejects out-of-scope destinations.
4. Record resolution errors, destination age, connection failures, and convergence delays. Document rollback criteria before replacing a discovery mechanism. Use `secure-redundant-apis` for API availability and `autoscaling-and-capacity-management` for replica sizing.

Deliver the resolution map, caching and connection refresh policies, instance removal procedure, and test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For clients calling a dynamically scaled service, register instances with health checks, refresh routes when an instance leaves, and test behavior when the resolver fails.
