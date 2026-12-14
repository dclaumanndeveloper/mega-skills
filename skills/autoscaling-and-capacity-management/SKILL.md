---
name: autoscaling-and-capacity-management
description: Use when sizing service replicas, designing autoscaling policies, or implementing and validating automatic scaling of APIs and workers. Use também para dimensionar réplicas, revisar políticas de autoscaling e testar escalonamento automático de APIs e workers.
---

# Automatic service scaling

Size capacity, propose policies and implement tests in the authorized environment. Preserve the service's targets and the capacity of its dependencies.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## Size

- Identify the platform, workload, traffic, seasonality, measured capacity per replica, startup and provisioning time. Use [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) and [slo-and-error-budget](../slo-and-error-budget/SKILL.md) as references.
- Define minimum and maximum replicas with a margin for spikes. Consider quotas, budget and the connection, concurrency and throughput limits of the database, broker and external services. Include pools, per-process concurrency and overlap during deploys in the calculation. Record the measurement basis and the uncertainties.
- Choose signals with a demonstrable relationship to demand. For APIs, assess in-flight requests or utilization when representative. For workers, assess queue age and depth, arrival rate and processing rate. Check that the platform can observe the signals when there are no replicas before enabling scale to zero.

## Implement

- Version the policy using the platform's features. Configure stabilization, rate-of-change limits and behavior for an unavailable metric. Verify the interaction between autoscaling, infrastructure limits and deployment policies.
- When adding capacity, wait for readiness before routing traffic. When reducing, stop accepting new tasks, drain work in progress and acknowledge messages only after persisting the result. Ensure that interrupted work can be resumed or redelivered idempotently.
- Preserve isolation, credentials and configuration per environment. Enable the policy on the authorized target and confirm the effective limits. When the provider already controls the replicas, use the compatible controls and record the limitations.

## Test and deliver

- In testing, reproduce demand rising and falling, startup delay, metric unavailability and saturation of a dependency. Check how many replicas were requested, how many became ready, reaction time, errors, latency, queue lag and use of the dependencies. Verify that scaling down preserves tasks in progress.
- Compare with the baseline and confirm recovery and rollback. Deliver the sizing, configuration, results, monitoring and checks pending per environment, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a RabbitMQ worker accumulates old messages, calculate the maximum replicas from the concurrency the database supports. Test whether scaling out reduces the lag without saturating connections. When scaling in, verify that the workers drain messages or allow safe redelivery.

## Related skills

- [database-connection-pooling](../database-connection-pooling/SKILL.md) to size database connections.
- [service-discovery-architecture](../service-discovery-architecture/SKILL.md) to discover instances that come and go.
- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) to forecast the load that sizes capacity.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) to reduce the energy consumption of the sizing.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
