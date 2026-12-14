---
name: microservices-observability
description: Use when implementing or improving continuous microservice monitoring with metrics, structured logs, distributed traces, dashboards, and alerts. Use também para instrumentar observabilidade em microserviços com métricas, logs estruturados, traces, painéis e alertas.
---

# Continuous microservice monitoring

Implement observability for the critical flows, from the initial request to the final result. Reuse existing tools and conventions when they fit the project.

## 1. Map the environment and the goals

- Detect the stack, runtimes, infrastructure, collectors, destinations for metrics, logs and traces, dashboards and alert routes. Map APIs, workers, queues, databases and external dependencies per environment. Identify gaps and duplication in the existing instrumentation.
- Define indicators and objectives for availability, error rate and latency of the critical flows. For asynchronous flows, consider success and the delay until completion, in addition to the HTTP response. If objectives are missing, record the baseline and provisional thresholds.
- For a project without a stack, use OpenTelemetry for instrumentation and collection, Prometheus for metrics and Grafana for visualization. When you need to store logs and traces, use compatible backends, such as Loki and Tempo. Configure alert routing with Grafana Alerting or Alertmanager according to the adopted design.

## 2. Instrument the signals

| Signal | What to implement |
| --- | --- |
| Metrics | Request rate, errors, latency histograms and saturation. For queues, depth, age of the oldest message, completion rate, retries and the failure queue when there is one. |
| Logs | Structured events with service, environment, version, level and correlation identifiers. Define the allowed fields and filter secrets, personal data, payloads and sensitive headers before emission. |
| Traces | Propagate W3C context across HTTP and RPC calls and through message metadata according to the protocol. Instrument publishing and consuming, recording attempts and using links between spans when there are batches, redeliveries or multiple origins. |
| Collection | Monitor the collector's health, ingestion lag and data drops. Limit cardinality with normalized route names and labels of bounded values. Keep user and request identifiers out of metric labels. Configure sampling, retention, authentication and access per environment. |

## 3. Create dashboards and alerts

- Provision dashboards and rules in the project's versionable mechanism. Show the flow's indicators first and allow drilling down by service, version and environment. Link metrics to logs and traces when the stack supports it.
- Define the window, severity, authorized destination, owner and response guidance per alert. When there is an SLO, evaluate alerts by error-budget burn rate. Treat missing data as a state of its own and group related alerts to avoid duplicates.
- Distinguish API unavailability, processing lag and collection failure. For an intermittent worker, evaluate the queue's age and processing rate even when the API is healthy.

## 4. Test and deliver

- In a test environment, generate representative traffic with success, failure and retry events. Confirm ingestion, end-to-end correlation, filtering of sensitive fields and that the dashboards work.
- Simulate a rule violation and the return to normal. Confirm triggering, delivery and resolution through the authorized test channel. Validate the behavior when the collector is unavailable.
- Deliver the instrumentation, collection configuration, dashboards, rules and operating instructions. Record coverage, thresholds, the checks run and the deployment items pending per environment.

## End-to-end completion for asynchronous workflows

1. Define durable acceptance, the terminal business outcome, deadline, and eligible cohort. Correlate producer, worker and downstream states by a stable operation ID. Keep IDs in traces and logs and use bounded metric labels.
2. Measure acceptance-to-completion latency and deadline attainment per logical operation. Count retries and redeliveries as separate attempts. Evaluate cohorts whose deadlines have elapsed and count overdue pending work as misses. Report younger pending work separately. Define cancellation, permanent failure and late completion semantics. Reconcile against authoritative state and distinguish missing telemetry from an idle workflow.
3. Alert on sustained misses or overdue work and link queue age, retries and completion rate. Delay a worker in staging while the API accepts requests. Verify overdue work appears before completion, delayed success is recorded once and recovery does not rewrite earlier misses.

## Production change markers

1. Publish deployment, feature flag, configuration and rollback events from authoritative systems. Record a stable event ID, service, environment, revision, effective UTC timestamp, affected region or cohort, and a link to the change record. Distinguish request, completion and verified traffic exposure. Exclude values that carry secrets or personal data.
2. Upsert duplicate events by stable ID and preserve lifecycle transitions. Show markers in dashboards scoped to the service and environment. Compare exposed and control cohorts in matching windows and check traffic volume, concurrent changes, and telemetry gaps before attributing a regression. Keep unique change IDs out of metric labels.
3. In staging, enable a flag for a small cohort and verify that the marker aligns with observed exposure. Compare errors and latency between cohorts. Reprocess an event and roll back the flag, checking that deduplication works and the rollback is visible. Record configuration, evidence and limitations.

## Dependency impact on user journeys

1. Define journey start, completion and user-visible outcome. Map sequential and parallel calls, timeouts, retries and fallbacks. Use representative traces with propagated context. Record missing spans and sampling limitations, and check cross-service timestamps for clock skew.
2. Identify waits on the critical path. Count sequential waits and the branch that gates each parallel join without summing overlapping spans. Track retry time and attempt errors separately from the final outcome. Distinguish a dependency failure masked by fallback from user-visible failure, and measure fallback latency and degraded results.
3. Compare affected and healthy cohorts under similar load. Correlate trace findings with journey latency, error rates and fallback metrics. Treat temporal association as a hypothesis until supported by evidence. In staging, delay a test dependency with fallback enabled and disabled in separate runs. Verify which calls delay completion, how the user outcome changes, and how incomplete traces affect confidence. Document evidence, impact and unverified paths.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

An API accepts orders, publishes to a queue and returns success, but the worker is behind. Propagate the context through the message and link the processing attempts to the original event. Show the queue's age, the completion rate and the worker's errors on the dashboard. Fire the lag alert even when the API is available and validate the flow with synthetic data.

- [Datadog Agent, APM, and monitors](../datadog-agent-apm-and-monitors/SKILL.md)
- [OpenTelemetry Collector configuration](../opentelemetry-collector-configuration/SKILL.md)
- [Uptime and endpoint monitoring](../uptime-and-endpoint-monitoring/SKILL.md)

In a partial installation, use equivalent checks and record pending items.

- [Prometheus and Grafana operations](../prometheus-and-grafana-operations/SKILL.md)
- [Telemetry governance and cost control](../telemetry-governance-and-cost-control/SKILL.md)

See [telemetry-schema-and-compatibility](../telemetry-schema-and-compatibility/SKILL.md).

## Detecting isolated tenant impact

- **Assess coverage.** Identify critical SaaS journeys where a healthy global SLO can hide a tenant-specific failure. Map bounded cohorts such as region, plan, or deployment cell, and record how to investigate individual tenants with little or no traffic.
- **Instrument and alert.** Group error rate and latency by bounded cohorts with a cardinality budget. Keep raw tenant identifiers out of metric labels and use access-controlled logs or traces for tenant-level diagnosis. For sparse traffic, apply minimum evidence thresholds to rate alerts and use synthetic checks with dedicated test tenants to cover critical paths.
- **Verify in staging.** Introduce a checkout failure for one test tenant while other tenants remain healthy. Verify that the synthetic check or cohort alert detects the impact, that restricted telemetry identifies the affected tenant, and that healthy low-traffic peers do not trigger alerts. Restore checkout and verify recovery.
