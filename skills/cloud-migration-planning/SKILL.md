---
name: cloud-migration-planning
description: "Use when planning and executing a migration of workloads from on-premises or another provider to the cloud: inventory, strategy, wave planning, cutover, and rollback. Use para planejar e executar a migração de cargas de infraestrutura própria ou de outro provedor para a nuvem: inventário, estratégia, ondas, virada e reversão."
---

# Cloud migration planning

This skill covers **moving workloads between infrastructure environments**. See `../database-migration/SKILL.md` for moves between databases, `../infrastructure-as-code/SKILL.md` for provisioning, `../multi-region-architecture/SKILL.md` for multi-region design, `../cloud-cost-optimization/SKILL.md` for costs, and `../incremental-legacy-modernization/SKILL.md` for gradual code modernization.

## Part 1 — Review and diagnosis

1. Define goals and constraints, including cost, data center contract expiration, resilience, timeline, compliance, and data residency. Record success criteria and who approves cutover.
2. Inventory workloads and dependencies, including applications, databases, queues, jobs, certificates, DNS, integrations, software licenses, network access, and data volumes. Use observed traffic alongside documentation to uncover implicit dependencies such as fixed IPs, file shares, and server-scheduled tasks.
3. Classify workloads by strategy (retain, rehost, replatform, refactor, replace, or retire). Record rationale, risk, and effort. Retire unused workloads to reduce migration scope.
4. Plan waves. Start with low-risk workloads, group dependencies, and define order, capacity, connectivity between environments during transition, and migration windows.
5. For each workload, set RTO and RPO, acceptance criteria, cutover and rollback plans with an explicit point of no return, and estimated cost compared with the current environment.

In **read-only mode**, deliver the inventory, classification, waves, and risks without changing environments. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Build the target environment as code with networking, identity, secrets, and observability from the start. Apply target security controls before receiving real data.
2. Rehearse each wave in isolation, covering data copying, performance, integrations, failures, and rollback. Measure latency and throughput against the source baseline using `../load-and-capacity-testing/SKILL.md`.
3. Execute cutover in the approved window. Lower DNS TTL in advance, pause or drain writes as necessary, verify a checklist, and enforce clear go/no-go and rollback criteria.
4. Keep the source available for the agreed period. Monitor errors, cost, and performance and shut down the source only after validation, following `../system-decommissioning/SKILL.md`.
5. Capture lessons from each wave and update plans for subsequent waves.

## Deliverables

Deliver the inventory, strategy classification, wave plan, rehearsal results, cutover and rollback procedures per workload, cost comparison, and pending checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a web application with a database and a scheduled job on an on-premises server, choose replatforming, map dependencies observed in traffic, rehearse the wave with a data copy, lower DNS TTL, and cut over with the old server available for rollback.

## Related skills

- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) for choosing migration services and providers.

In a partial installation, apply equivalent minimum checks and record pending items.
