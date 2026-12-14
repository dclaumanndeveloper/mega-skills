---
name: real-user-monitoring
description: "Use when instrumenting real user monitoring for browser experience, Web Vitals, client errors, and release comparisons. Use para instrumentar monitoramento de usuários reais para experiência no navegador, Web Vitals, erros e comparação de releases."
---

# Real user monitoring

## Part 1 — Review and planning

Identify affected journeys, navigation modes, browsers, consent requirements, release tags, and capture limitations. Define route templates, device cohorts, sampling, privacy rules, and minimum evidence for comparisons. In read-only mode, deliver the instrumentation plan.

## Part 2 — Implementation and validation

1. Reuse a compatible SDK or Web Vitals library. Capture supported field timings and errors with bounded route and release attributes. Instrument SPA navigation where supported and label measurements by their semantics. Respect consent and remove URL identifiers, payloads and sensitive fields before sending.
2. Verify events end to end with a test browser and compare with browser timing evidence. Check consent-denied sessions, retries, release attribution and sample coverage. Report missing metrics and low-sample cohorts explicitly and avoid inferring health from missing telemetry.
3. Create dashboards and alerts by journey, device and version. Use matched cohorts and sufficient sample size to compare p75 and error rates. Pair with synthetic checks to diagnose traffic or collection gaps. Deliver instrumentation, privacy settings, dashboards and validation evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Compare checkout interaction latency before and after a release for mobile users while checking sample size, release assignment, and synthetic uptime separately.

- [browser-monitoring](../browser-monitoring/SKILL.md)
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
