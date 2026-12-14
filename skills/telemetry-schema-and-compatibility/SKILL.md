---
name: telemetry-schema-and-compatibility
description: "Use when versioning telemetry schemas or migrating metric names, units, log fields, or span attributes without breaking consumers. Use para versionar contratos de telemetria e migrar nomes, unidades ou atributos preservando consultas, alertas e SLOs."
---

# Telemetry schema and compatibility

## Part 1 — Review and planning

1. Inventory producers, Collectors, storage and consumers such as dashboards, alerts, SLOs and external integrations. Record signal names, types, units, aggregation and temporality, required fields, cardinality limits, and owners. Compare applicable semantic conventions and protect sensitive data.
2. Classify changes by consumer impact, including renamed fields, units, histogram buckets, required attributes and altered meaning. Define coexistence, rollback, and retirement criteria. In read-only mode, deliver the contract, consumer inventory, and migration plan.

## Part 2 — Implementation and validation

1. Version the contract and add representative metric, log and trace fixtures. Validate producer output and expected queries in CI. Use explicit versions or distinct names for incompatible signals. For transforms in the pipeline, use [opentelemetry-collector-configuration](../opentelemetry-collector-configuration/SKILL.md).
2. Roll out consumers and producers in a compatible order. During dual publication, select one representation per source and normalize units before combining aggregates. Preserve alert thresholds, histogram semantics, and SLO denominators. Verify that rollback can still feed current consumers.
3. Test old-only, new-only and mixed deployments, including missing attributes and partial rollout. Validate dashboards and alert firing and recovery with representative inputs. Track adoption and retire old signals only after dependent consumers have migrated and the rollback window has passed.
4. Deliver the versioned contract, compatibility tests, rollout evidence, rollback procedure and pending consumers.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Migrate a latency histogram from milliseconds to seconds under a new metric name. Scale thresholds and buckets consistently and verify the same alert outcome during mixed deployment without counting requests twice.

In a partial installation, use equivalent pipeline and query checks and record pending items.
