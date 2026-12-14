---
name: prometheus-and-grafana-operations
description: "Use when operating Prometheus scrape targets, PromQL rules, and provisioned Grafana dashboards. Use para operar coleta Prometheus, regras PromQL e painéis Grafana provisionados."
---

# Prometheus and Grafana operations

## Part 1 — Review and planning

Inventory scrape targets, discovery, transport security, metric names, label cardinality, dashboard consumers and owners. Define collection intervals, freshness, and requirements for alerts. In read-only mode, deliver the target and dashboard plan.

## Part 2 — Implementation and validation

1. Configure discovery, scoped credentials and TLS where appropriate. Review relabeling and verify active, dropped and failing targets. Set retention and capacity against observed ingestion. Keep service and environment labels consistent.
2. Version PromQL recording and alerting rules. Use appropriate rate windows, preserve denominators, and account for resets and missing series. Validate config and rules with promtool and test representative series for normal, absent, and failing data.
3. Provision Grafana data sources and dashboard JSON with stable UIDs and environment variables. Check queries against real sample data. Distinguish failed scrape, no traffic, and missing target configuration. Deliver configurations, verification evidence and rollback steps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Disable one scrape target in staging and verify dashboard and alert outcomes differ from a service receiving zero requests.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.

See [loki-and-tempo-operations](../loki-and-tempo-operations/SKILL.md).
