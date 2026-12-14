---
name: business-continuity-and-disaster-recovery-planning
description: "Use when planning business continuity and disaster recovery for services and the organization: impact analysis, recovery objectives per service, continuity and recovery plans, communication, recurring exercises and coordinated recovery of distributed databases, queues and services. Use para planejar continuidade de negócio e recuperação de desastres de serviços e da organização: análise de impacto, objetivos de recuperação por serviço, planos de continuidade e recuperação, comunicação, exercícios recorrentes e recuperação coordenada de bancos, filas e serviços distribuídos."
---

# Business continuity and disaster recovery

This skill covers the **organization-level and per-service plan for continuing to operate after a disaster**. The mechanics of copies and restoration are in [backup-and-recovery](../backup-and-recovery/SKILL.md), failover architecture is in [multi-region-architecture](../multi-region-architecture/SKILL.md), running the event is in [incident-response](../incident-response/SKILL.md), failure testing is in [service-resilience-testing](../service-resilience-testing/SKILL.md) and proof of controls for audit is in [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md).

## Part 1 — Reading and planning

1. List the business processes and the services that support them, with the owner of each. Do the impact analysis: what stops, how much each hour of interruption costs (revenue, fines, reputation, safety of people) and from when the damage becomes unacceptable.
2. Define for each service the maximum time of interruption, the RTO and RPO, and classify them into tiers (critical, important, tolerant). The objectives come from the business and guide the investment; do not derive them from what the current infrastructure can do.
3. Map dependencies: other services, vendors, data, keys, DNS, identity, people with exclusive knowledge, locations and contracts. Look for single points of failure and circular dependencies in recovery (the recovery tool depends on what went down).
4. List the plausible scenarios (loss of a region or provider, ransomware, large-scale human error, vendor unavailability, loss of key personnel, physical disaster) and which already have a response.
5. For each distributed flow, map the recovery order of services, databases, queues, caches and integrations. Identify the source of truth for each effect, deduplication records and points where a message may have been acknowledged while its effect is missing from the backup.
6. Build a per-component matrix of restore points, log positions, retained events, in-flight operations and compatibility evidence. Correlate business identifiers and versions. Matching timestamps across independent systems do not prove a consistent cut. Flag retention gaps and unverified dependencies.

In **read-only mode**, deliver the findings on the existing continuity plan in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Choose the strategy per service tier (restore from backup, warm standby, active-passive or active-active), weighing cost and objectives, and record what is left uncovered by conscious decision.
2. Write the plans: continuity (how the business operates in a degraded mode, with manual procedures and priorities) and technical recovery per service (restoration order, steps, owners, checks and criteria for returning). Store them outside the infrastructure that could go down and keep a printed or offline copy of the contacts and emergency access.
3. Define the governance of the event: who declares the disaster, who is in command, the contact tree, alternative communication channels, decisions that require authority and how to inform customers, partners and authorities within the legal deadlines.
4. Test the plans at increasing levels: a tabletop with the decision makers, restoring a service in an isolated environment, and a failover exercise in an authorized window. Measure the actual time and data loss against the RTO and RPO, according to [backup-and-recovery](../backup-and-recovery/SKILL.md).
5. Record gaps, fix and retest. Update the plans on each relevant change in architecture, vendor or organization, and at least once a year, and keep the history of the exercises as evidence.

### Coordinated recovery of distributed systems

1. Rehearse in isolation with synthetic data and simulated external integrations. During authorized live recovery, preserve initial state, fence former writers and stop publishers, consumers and scheduled jobs before changing read positions. Record who authorizes each stage.
2. Recover identity, network and key prerequisites. Restore authoritative stores and processing records alongside the original environment. Compare restored state with per-partition consumer positions and available events. If history is missing, pause the affected flow and quantify the gap.
3. Use [cross-system reconciliation](../cross-system-data-reconciliation/SKILL.md) to classify missing, duplicate or uncertain effects. Check provider records before repeating external operations. Isolate unresolved cases and limit [event replay](../event-replay-and-dlq-recovery/SKILL.md) to the verified range with per-entity ordering and durable deduplication.
4. Rebuild [projections](../read-models-and-projections/SKILL.md) from reconciled state. Invalidate stale caches and repopulate them under bounded load. Check balances, reservations, relationships and pending events before reactivating each flow.
5. Validate an end-to-end transaction and restore traffic in stages. Monitor discrepancies, duplicates, errors and queue age. If agreed thresholds are exceeded, pause expansion, preserve new writes and reconcile them before any return to the former environment.
6. Compare elapsed time from disruption to verified restoration against RTO and the gap between the last consistent pre-failure point recovered and disruption against RPO. Deliver the matrix, executed sequence, confirmed losses, uncertainties and evidence per flow. Distinguish estimates from measurements.

## Delivery

Deliver the impact analysis, the objectives per service tier, the dependency map, the continuity and recovery strategy and plan, the event governance, the schedule and results of the exercises and the list of gaps with owners and deadlines.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For business continuity and disaster recovery planning, rehearse coordinated recovery of distributed order services, databases and queues. With a one-hour RTO and five-minute RPO, simulate a charge confirmed after backup with its message already consumed. Restore the payment link without charging again and verify a single inventory reservation. If service returns in 95 minutes, record the 35-minute overrun and assess RPO separately.

## Related skills

- [backup-and-recovery](../backup-and-recovery/SKILL.md) for copies, restoration and measuring RTO and RPO.
- [multi-region-architecture](../multi-region-architecture/SKILL.md) for the failover architecture across regions.
- [incident-response](../incident-response/SKILL.md) to run the event when the disaster occurs.
- [service-resilience-testing](../service-resilience-testing/SKILL.md) to test dependency failures in a controlled way.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
