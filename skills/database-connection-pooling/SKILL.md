---
name: database-connection-pooling
description: "Use when sizing or auditing database connection pools, diagnosing checkout saturation, or validating driver and ORM session semantics. Use para dimensionar pools de banco, diagnosticar espera por conexões e validar a compatibilidade de sessões com drivers e ORMs."
---

# Database connection pooling and session compatibility

## Part 1 — Reading and diagnosis

1. Identify the engine, provider, driver, ORM and versions. Draw the path from the client to the database, including per-process pools and intermediate proxies. Inventory applications, workers, migrations and direct connections. Record which limits apply per node, per proxy instance and per user and database combination.
2. Calculate the maximum demand per target from the per-pool limit, the number of processes and the planned maximum number of replicas. Include simultaneous versions during deploys, other clients and capacity reserved for operations. With a proxy, count client connections and physical database connections separately. Include the redistribution expected on failures.
3. Measure open, busy and idle connections, connection wait, timeouts, long transactions and reconnections. Compare these data with query latency to locate the contention.
4. Identify dependencies on session state, such as temporary tables, parameter changes, session locks, notification subscriptions and prepared statements. Confirm the support of the engine, driver, ORM and proxy for each reuse mode.

In **read-only mode**, deliver the inventory, the budget per target, the compatibility matrix and a test plan. Record findings in `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Size each layer within the calculated budget. Limit the queue and the wait for a connection according to the operation's deadline. Coordinate connect, acquire and query timeouts, and apply bounded reconnections with backoff and jitter. Preserve capacity for operational intervention.
2. Choose the supported mode for each client. In transaction mode, keep local settings within the same transaction, where supported. Use session mode or a dedicated connection for incompatible dependencies. Validate driver-protocol prepared statements and SQL prepare commands separately.
3. Make sure the connection is returned on errors and cancellations. Roll back before reuse and discard connections whose state cannot be safely restored. Drain the pools on shutdown. Treat connection loss during a commit as an uncertain outcome and repeat writes only with idempotency or reconciliation guarantees.
4. Force the physical connection to change between transactions and the same backend to be reused by different clients. Check temporary tables, settings, aborted transactions and the absence of residual state between clients. Test transactions and prepared statements with the real versions and configurations.
5. Rehearse peak load, a deploy with old and new replicas, draining and reconnection after a failure. Show that the physical limits are respected, the queue stays bounded and the application recovers without a storm of new connections. Compare the connection wait, the timeout rate and the latency with the defined criteria.

## Delivery and limits

Deliver the versioned configuration, the budget, the compatibility matrix, the before and after metrics and the rollback procedure. Record the tests run and the scenarios still pending.

See `../database-performance-optimization/SKILL.md` for query bottlenecks and `../workload-failure-isolation/SKILL.md` for isolation between workloads. In a partial installation, use the available metrics and the documentation for the engine, driver and proxy.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the application waits for connections at peaks, calculate the per-instance limit from the database maximum and the number of replicas, measure the connection wait and validate the driver's behavior when returning connections to the pool.
