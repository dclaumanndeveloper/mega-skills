---
name: loki-and-tempo-operations
description: "Use when operating Grafana Loki and Tempo for log and trace ingestion, retention, queries, and incident correlation. Use para operar Grafana Loki e Tempo, configurar ingestão e retenção, consultar sinais e correlacionar logs e traces."
---

# Loki and Tempo operations

## Part 1 — Review and planning

1. Inventory Loki and Tempo versions, ingest paths, volume, query patterns, storage, retention, and tenant boundaries. Identify queries that responders must be able to run and agree on freshness and recovery objectives.
2. Map Grafana data sources, workloads, and trace context fields. Decide which low-cardinality labels belong in Loki and which fields belong in structured metadata or log content. In read-only mode, deliver findings, design, and validation criteria.

## Part 2 — Implementation and validation

1. Configure supported backend deployments with authenticated ingress and query access, environment isolation, supported object storage, and explicit retention. Verify lifecycle settings against each backend's compaction and retention requirements. Use [opentelemetry-collector-configuration](../opentelemetry-collector-configuration/SKILL.md) for collection and export.
2. Configure Loki labels and Tempo resource attributes consistently for service and environment. Keep trace IDs and request IDs out of Loki index labels. Provision Grafana data sources with stable identifiers and configure links between logs and traces. Validate representative LogQL and TraceQL queries with scoped filters and time ranges.
3. Track ingestion errors, limits, storage access failures, query latency and dropped signals. Test storage or ingestion interruption in staging, verify telemetry loss and recovery, and assess retention without deleting production data. Confirm isolation with test identities and data.
4. Deliver configuration, query and correlation examples, retention and recovery procedures, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Generate a synthetic failure in staging, find the log in Loki, and open its trace in Tempo from Grafana. Confirm both signals are attributed to the right service and unavailable from an unrelated tenant.

In a partial installation, use equivalent collection checks and record pending integrations.
