---
name: mobile-app-observability
description: "Use when monitoring mobile app startup, hangs, network transitions, and journey performance across releases and device cohorts. Use para monitorar inicialização, travamentos, mudanças de rede e desempenho de jornadas móveis por versão e faixa de aparelho."
---

# Mobile app observability

## Part 1 — Review and planning

1. Identify supported OS and devices, release channels, existing instrumentation, and platform reporting such as Android vitals or MetricKit. Map cold and warm launches, responsiveness signals, network transitions, and critical journeys. Record each signal's definition, denominator, availability and reporting delay.
2. Define version, OS and device-tier cohorts, sample sizes, consent and privacy rules, and collection overhead limits. In read-only mode, deliver the baseline, signal matrix and instrumentation plan.

## Part 2 — Implementation and validation

1. Reuse a supported SDK and platform reports. Measure launch milestones and critical journey timings separately. Record Android ANRs and iOS hangs according to platform definitions without combining unlike denominators. Use [sentry-error-monitoring-and-triage](../sentry-error-monitoring-and-triage/SKILL.md) for crash capture and debug symbols.
2. Attach bounded metadata for build, device tier, OS and network state. Use bounded local buffering and retries within consent and retention rules. Verify deduplication when reconnecting and remove sensitive URLs or payloads before collection. Account for late and missing reports.
3. Compare equivalent cohorts across rollout stages and monitor startup percentiles, hangs and journey failures alongside crashes. Set minimum samples and escalation criteria. Test with representative physical devices and controlled offline and network-switch scenarios. Deliver instrumentation, dashboards, collection limits and validation evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Roll out to a test cohort and verify that a launch-time regression on entry-level devices is visible even when crash rates remain stable.

In a partial installation, use equivalent release and crash checks and record pending items.
