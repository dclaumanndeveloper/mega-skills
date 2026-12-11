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

### Example

Stop a test exporter temporarily and verify the Collector queues data within its limits and drains after recovery.

- [microservices-observability](../microservices-observability/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
