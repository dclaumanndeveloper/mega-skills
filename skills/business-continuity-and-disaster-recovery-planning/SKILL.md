---
name: business-continuity-and-disaster-recovery-planning
description: "Use when planning business continuity and disaster recovery for services and the organization: impact analysis, recovery objectives per service, continuity and recovery plans, communication, and recurring exercises. Use para planejar continuidade de negócio e recuperação de desastres de serviços e da organização: análise de impacto, objetivos de recuperação por serviço, planos de continuidade e recuperação, comunicação e exercícios recorrentes."
---

# Business continuity and disaster recovery

This skill covers the **organization-level and per-service plan for continuing to operate after a disaster**. The mechanics of copies and restoration are in [backup-and-recovery](../backup-and-recovery/SKILL.md), failover architecture is in [multi-region-architecture](../multi-region-architecture/SKILL.md), running the event is in [incident-response](../incident-response/SKILL.md), failure testing is in [service-resilience-testing](../service-resilience-testing/SKILL.md) and proof of controls for audit is in [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md).

## Part 1 — Reading and planning

1. List the business processes and the services that support them, with the owner of each. Do the impact analysis: what stops, how much each hour of interruption costs (revenue, fines, reputation, safety of people) and from when the damage becomes unacceptable.
2. Define for each service the maximum time of interruption, the RTO and RPO, and classify them into tiers (critical, important, tolerant). The objectives come from the business and guide the investment; do not derive them from what the current infrastructure can do.
3. Map dependencies: other services, vendors, data, keys, DNS, identity, people with exclusive knowledge, locations and contracts. Look for single points of failure and circular dependencies in recovery (the recovery tool depends on what went down).
4. List the plausible scenarios (loss of a region or provider, ransomware, large-scale human error, vendor unavailability, loss of key personnel, physical disaster) and which already have a response.

In **read-only mode**, deliver the findings on the existing continuity plan in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Choose the strategy per service tier (restore from backup, warm standby, active-passive or active-active), weighing cost and objectives, and record what is left uncovered by conscious decision.
2. Write the plans: continuity (how the business operates in a degraded mode, with manual procedures and priorities) and technical recovery per service (restoration order, steps, owners, checks and criteria for returning). Store them outside the infrastructure that could go down and keep a printed or offline copy of the contacts and emergency access.
3. Define the governance of the event: who declares the disaster, who is in command, the contact tree, alternative communication channels, decisions that require authority and how to inform customers, partners and authorities within the legal deadlines.
4. Test the plans at increasing levels: a tabletop with the decision makers, restoring a service in an isolated environment, and a failover exercise in an authorized window. Measure the actual time and data loss against the RTO and RPO, according to [backup-and-recovery](../backup-and-recovery/SKILL.md).
5. Record gaps, fix and retest. Update the plans on each relevant change in architecture, vendor or organization, and at least once a year, and keep the history of the exercises as evidence.

## Delivery

Deliver the impact analysis, the objectives per service tier, the dependency map, the continuity and recovery strategy and plan, the event governance, the schedule and results of the exercises and the list of gaps with owners and deadlines.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an order system classified as critical, with an RTO of 1 hour and an RPO of 5 minutes, write the failover plan to the secondary region, hold a tabletop exercise with the leadership, run the restoration in an isolated environment, measure 95 minutes and prioritize automating the slowest step.

## Related skills

- [backup-and-recovery](../backup-and-recovery/SKILL.md) for copies, restoration and measuring RTO and RPO.
- [multi-region-architecture](../multi-region-architecture/SKILL.md) for the failover architecture across regions.
- [incident-response](../incident-response/SKILL.md) to run the event when the disaster occurs.
- [service-resilience-testing](../service-resilience-testing/SKILL.md) to test dependency failures in a controlled way.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
