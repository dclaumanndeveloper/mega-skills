---
name: datadog-agent-apm-and-monitors
description: "Use when configuring Datadog Agent, APM, correlated logs, or Datadog monitors. Use para configurar Datadog Agent, APM, logs correlacionados ou monitores do Datadog."
---

# Datadog Agent, APM, and monitors

## Part 1 — Review and planning

Inventory the Datadog site, services, existing agents, runtimes, owners, tag conventions and cost limits. In read-only mode, deliver findings and a rollout plan.

## Part 2 — Implementation and validation

1. Use a supported Agent deployment and runtime instrumentation, reusing existing routes to avoid duplicate ingestion. Store API keys in a secret manager and verify the site and egress configuration. Apply consistent service, env, and version tags and redact sensitive payloads.
2. Verify Agent health and trace delivery from a test request. Correlate logs with traces, check service attribution and tag cardinality, and tune sampling and retention against budget.
3. Version monitors where supported. Set routing, windows, missing-data handling and recovery thresholds. Test alert and recovery with a controlled event and confirm notification receipt. Deliver configuration, evidence and rollback steps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Send a synthetic request through two services, find the correlated trace and logs, and validate a test monitor's recovery.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
