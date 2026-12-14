---
name: multi-region-architecture
description: "Use when designing, reviewing, or testing multi-region application architecture, including traffic steering, state placement, consistency trade-offs, data residency, and regional failover (e.g. run in two cloud regions, regional failover, data residency, latency for distant users). Use para projetar, revisar e testar arquitetura multirregião: roteamento de tráfego, posicionamento de estado, consistência, residência de dados e failover regional (p. ex.: rodar em duas regiões da nuvem, failover regional, residência de dados, latência para usuários distantes)."
---

# Multi-region architecture

This skill covers the **application design** across regions. Database replication is in `../database-replication-and-failover/SKILL.md`, backups and restoration in `../backup-and-recovery/SKILL.md` and customer placement in `../saas-tenant-placement-architecture/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Define with the owners the reason for going multi-region: availability when a region is lost, latency for distant users or data residency. Record the RTO and RPO targets per flow and how much cost and complexity is acceptable. Record flows that may be unavailable or degraded in a region.
2. Map the components per region: traffic entry, DNS and load balancing, application tier, queues, caches, object storage, databases, identity, secrets and external dependencies that exist in a single region. Identify what is shared state, what is local and what has no recovery plan.
3. Choose the model per flow: active-passive, active-active, or per cell or tenant. Record the consistency requirements (write in one region and read locally, multi-leader with conflict resolution), the legal residency constraints and the effect of inter-region lag on the business invariants.

In **read-only mode**, deliver the matrix `component | model per region | consistency | single point of failure | gap` and record the findings in `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Define where each piece of data is written and how it is replicated, with explicit conflict resolution when there are writes in more than one region. Ensure that critical invariants, such as balance and uniqueness, have an authoritative region or a coordination mechanism. Respect residency with routing and storage per jurisdiction.
2. Configure traffic entry with deep health checks, routing policies by latency or failure and a TTL compatible with the RTO. Prevent a shallow check from hiding broken dependencies and prevent failover from diverting all traffic to a region without capacity. Keep reserved capacity to absorb the lost region.
3. Eliminate hidden cross-dependencies: synchronous calls between regions, secrets, identity and configuration in a single region, and queues with no mirror. Prefer that each region operates autonomously and degrades non-essential flows.
4. Plan the failover and the return: decision criteria, who authorizes, automatic and manual steps, reconciliation of data written during the split and the gradual return. Use `../cross-system-data-reconciliation/SKILL.md` to check divergences and `../workload-failure-isolation/SKILL.md` to limit the impact.
5. Validate in an isolated environment or an authorized window: loss of a region, a partition between regions, high replication lag, return after the failover and simultaneous writes in two regions. Measure the RTO and RPO obtained against the targets, confirm that the invariants were preserved and record what could not be tested.

## Delivery

Deliver the design per component, the consistency model, the failover and return plan, the cost estimate and the test evidence. Mark components, regions and scenarios not yet verified. Failover exercises in production require explicit authorization.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In an API with a primary database in one region, define the authoritative region for writes, replicate reads to the secondary region, validate the database's health at the load balancer and test promoting the secondary, measuring the RPO.

## Related skills

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) for the disaster recovery plan.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
