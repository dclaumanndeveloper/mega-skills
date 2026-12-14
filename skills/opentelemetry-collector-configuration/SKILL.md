---
name: opentelemetry-collector-configuration
description: "Use when configuring or troubleshooting OpenTelemetry Collector pipelines, OTLP endpoints, and export reliability. Use para configurar ou diagnosticar pipelines, endpoints OTLP e confiabilidade de exportação do OpenTelemetry Collector."
---

# OpenTelemetry Collector configuration

## Part 1 — Review and planning

Map signals, OTLP transports, deployment topology, Collector distribution and backend limits. Decide where to apply filtering, batching, sampling and buffering. In read-only mode, deliver the pipeline and failure-mode plan.

## Part 2 — Implementation and validation

1. Pin a supported Collector version and verify component availability. Configure receivers, processors and exporters per signal and reference them in service pipelines. Scope receiver interfaces and enforce authentication and TLS across trust boundaries. Load credentials from approved secret sources.
2. Configure memory limits, batch sizes, bounded queues and retries according to throughput and loss targets. Use persistent storage where restart durability is required and supported. Remove sensitive attributes before export. For tail sampling, route spans for the same trace consistently.
3. Validate configuration and test with synthetic metrics, logs and traces. Check accepted, exported and dropped signals, queue usage and recovery after an exporter outage. Deliver configuration, limits, evidence and rollout or rollback steps.

## End-to-end monitoring of telemetry delivery

1. Emit identifiable synthetic signals without sensitive data through critical pipelines. Use bounded-cardinality identity, a delivery window, and a representative ingestion and export route.
2. Verify arrival at the backend using a probe independent of the monitored Collector. Alert on missing or late signals and monitor the probe itself through an independent channel. Distinguish idle applications, failed emission, pipeline lag, and failed backend verification.
3. In staging, simulate disconnected ingestion, blocked export, and an interrupted probe. Verify lag, alerting, recovery and signal loss. Deliver configuration, evidence, and response steps per scenario.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Stop a test exporter temporarily and verify the Collector queues data within its limits and drains after recovery.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
