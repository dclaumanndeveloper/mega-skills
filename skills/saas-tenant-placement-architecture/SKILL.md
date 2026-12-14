---
name: saas-tenant-placement-architecture
description: "Use when a SaaS platform needs to place tenants in shared pools, deployment cells, or dedicated instances, or move them between placements. Use ao definir a alocação e o roteamento de clientes SaaS."
---

# SaaS tenant placement architecture

## Part 1 — Review and diagnosis

1. Inventory deployment units, regions, and per-tenant dependencies, including compute, databases, queues, caches, search, files, telemetry, and backups. Identify the authoritative tenant placement registry and every path that reads or caches its mappings.
2. Establish residency restrictions and contractual commitments before evaluating capacity, cost, and service levels. Compare shared infrastructure, multi-tenant deployment cells, and dedicated instances. Record measurable criteria for initial placement, reserved capacity, and relocation. Include peak load, tenant contention, cell failure impact, and destination headroom.
3. Define the placement registry contract with organization identity, destination, region, revision, and migration state. Map dependencies that must move together and those that can remain shared. Define how new operations at the old location will be blocked and who authorizes a move. In read-only mode, deliver findings and the plan.

## Part 2 — Implementation and validation

1. Resolve the destination using the authenticated organization and authoritative registry. Enforce placement in APIs and asynchronous tasks. Verify that the organization can operate at the destination at the point of read or write. If placement is unknown or the revision is stale, revalidate before serving data or producing effects. Preserve isolation using `authorization-and-tenant-isolation`.
2. Before moving a tenant, verify each destination component meets tenant constraints, including temporary copies, logs, backups, and recovery routes. Reserve capacity and rehearse on synthetic data. Reuse `database-migration` to move and reconcile data and `incremental-legacy-modernization` to transfer write authority where environments coexist.
3. At authorized cutover, handle queued and in-flight operations according to their placement revision. Block stale operations at the source and publish the new revision after integrity checks. Invalidate routing caches and verify workers holding stale state cannot act for that organization at the wrong destination.
4. Test a move from a shared pool to a dedicated environment, stale caches, worker restarts, and a destination that violates residency constraints. Check calls, events, queues, and copies per organization. Before rollback, verify the selected route is still authorized and reconcile data accepted since cutover. When the rollback window ends, apply retention policy to old copies and verify removal of legacy routes.

Deliver the placement matrix, routing contract, capacity and residency criteria, migration plan, and test evidence. Use `autoscaling-and-capacity-management` to size replicas within a chosen environment.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a large tenant with isolation requirements, select shared pool, cell, or dedicated instance placement, configure routing, and test moving the tenant between placements.
