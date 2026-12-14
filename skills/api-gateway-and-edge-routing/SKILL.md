---
name: api-gateway-and-edge-routing
description: "Use when designing, reviewing, or changing an API gateway, reverse proxy, or ingress: routing, TLS termination, authentication at the edge, timeouts, retries, header handling, and rollout of route changes. Use para projetar, revisar ou alterar API gateway, proxy reverso ou ingress: roteamento, terminação de TLS, autenticação na borda, timeouts, retentativas, cabeçalhos e implantação de mudanças de rota."
---

# API gateway and edge routing

This skill covers the **entry layer between clients and services** (gateway, reverse proxy, ingress). Rate limits and backpressure live in `../rate-limiting-and-backpressure/SKILL.md`, browser security headers in `../browser-security-headers/SKILL.md`, cache and CDN in `../cache-strategy-and-invalidation/SKILL.md`, application authentication in `../authentication-and-session-management/SKILL.md` and authorization in `../authorization-and-tenant-isolation/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Survey the topology: what sits in front of what (CDN, load balancer, gateway, ingress, services), where TLS terminates, who sets each header and how configurations are versioned and deployed.
2. Map the routes: host, path, method, destination, API version, priority among rules, redirects and health or administrative routes. Look for overlapping rules, forgotten routes and internal services exposed by mistake.
3. Review what the gateway decides: authentication and token validation at the edge, passing identity to the services in a way the client cannot forge (headers such as `X-Forwarded-*` and user headers), limits on body and header size, CORS and protection against malformed requests (WAF, when present).
4. Review resilience: per-route timeouts (client, gateway and service consistent), retries only for idempotent operations, circuit breakers, connection limits, health checks, behavior when instances shut down and streaming or WebSocket.
5. Review observability: propagated correlation identifier, access logs without sensitive data, per-route metrics (latency, errors, saturation) and alerts, per `../microservices-observability/SKILL.md`.

In **read-only mode**, deliver the route map, the findings in the format `Severity | Origin | Evidence | Applicability/State | Recommended action` and the change plan, without altering the configuration.

## Part 2 — Implementation and validation

1. Validate the configuration before applying (lint, syntax test, `diff` and a staging environment) and keep the routes as versioned code.
2. Make small, reversible changes: a new route, a timeout adjustment, removal of an improper exposure or a TLS migration, one at a time, with success and rollback criteria defined beforehand.
3. Roll out new routes gradually (traffic percentage, canary or by header) and watch the error rate and latency before widening. For version migrations, keep the old route until traffic drops, per `../api-contract-compatibility/SKILL.md`.
4. Test: routing by host and path, rule precedence, headers forged by the client, a body above the limit, cascading timeouts, an unavailable service and certificate renewal.
5. Document the topology, the routes and the rollback procedure, and remove obsolete rules and certificates.

## Delivery

Deliver the route map, the findings, the validated changes, the evidence from the tests and the gradual rollout, the rollback plan and what remained unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a service trusts a user header that the client can also send, make the gateway strip the incoming header and rewrite it from the validated token, and test with a forged request that the service ignores the client's value.

## Related skills

- [api-composition-and-bff](../api-composition-and-bff/SKILL.md) to compose responses and build BFFs.
- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) to deliver real-time updates.
- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) for WAF, DDoS and bot protection at the edge.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
