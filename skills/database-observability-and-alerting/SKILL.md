---
name: database-observability-and-alerting
description: "Use when setting up continuous database monitoring for connection waits, locks, query latency, replica lag, storage, and alerts. Use para configurar coleta contínua e alertas de bancos sobre conexões, bloqueios, latência, replicação e capacidade."
---

# Database observability and alerting

## Part 1 — Review and planning

1. Inventory engines, versions, providers, primary and replica roles, application pools, and existing telemetry. Verify which signals are supported and their sampling and delay. Record baselines and owners for critical workloads.
2. Distinguish waiting in the application pool from server saturation and query execution. Map connections, locks, latency, replica lag, storage growth and collection health to an operator action. In read-only mode, deliver the coverage matrix and plan.

## Part 2 — Implementation and validation

1. Reuse provider metrics or deploy a supported exporter with minimum read privileges. Limit query scope and frequency and measure overhead. Use normalized query fingerprints when available and exclude literals, credentials, and sensitive query parameters from telemetry. Record unavailable signals.
2. Build dashboards by logical cluster, role, and environment. Show pool wait alongside active server connections, execution latency, contention, replica lag and storage headroom. Distinguish missing metrics and collector failures from a genuine idle workload.
3. Set alerts against observed baselines and operational limits. Use sustained windows, explicit no-data and recovery behavior, and routing to an actionable runbook. Use [database-performance-optimization](../database-performance-optimization/SKILL.md) for targeted diagnosis.
4. Exercise pool saturation, lock contention and interrupted collection in an isolated environment. Verify alert delivery and recovery, metric attribution, and overhead. Deliver configuration, dashboards, runbooks and validation evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Saturate an application pool in staging. Verify that the alert reports pool wait and the dashboard shows whether the database still has spare connections.

In a partial installation, use equivalent database checks and record pending validation.
