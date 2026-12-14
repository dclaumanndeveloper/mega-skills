---
name: on-call-and-operational-readiness
description: "Use when setting up or improving on-call rotations, alert quality, escalation, handoffs, and operational readiness reviews before a service goes to production or changes owners. Use para montar ou melhorar escalas de plantão, qualidade dos alertas, escalonamento, passagem de turno e revisões de prontidão operacional antes de um serviço ir para produção ou mudar de responsável."
---

# On-call and operational readiness

This skill covers **who responds, with what means and under what conditions a service can be operated**. Responding to an incident in progress is in [incident-response](../incident-response/SKILL.md), creating alerts is in [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md), reliability objectives are in [slo-and-error-budget](../slo-and-error-budget/SKILL.md), review of a specific release is in [release-readiness-review](../release-readiness-review/SKILL.md) and knowledge transfer is in [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md).

## Part 1 — Reading and planning

1. Gather the current state: who is on call today, at what hours, through which channel, how many pages per week, how many outside working hours and how many required action. Alerts that don't call for action are noise and wear the team down.
2. Classify each existing alert as actionable, informational or noise, and check that it has an owner, severity, runbook and closing criterion. Identify duplicate alerts, those without an owner or those that fire on symptoms with no user impact.
3. Check the service's readiness: reliability objectives, health dashboards, logs and traces with a correlation identifier, runbooks for the most likely failures, tested backups, capacity limits, dependencies and contacts, and the ability to roll back a change.
4. Assess the sustainability of the rotation: rotation size, vacation and holiday coverage, on-call compensation, rest time after a night page and the amount of repetitive work (toil).

In **read-only mode**, deliver the findings on on-call and operational readiness in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Define the rotation with at least two people per role (primary and backup), clear hours, swap rules and an escalation with deadlines: who is called, how long without a reply before moving to the next person and when to involve management or other teams.
2. Reduce noise: delete or downgrade alerts with no action, group duplicates, alert on user impact and on the error-budget burn rate, and not on every possible cause. Every alert that wakes someone needs a runbook with an initial check, a safe action and a criterion for escalating.
3. Standardize the handoff: a short record of what is degraded, recent changes, open incidents, pending actions and risks in the next hours, in a single searchable place.
4. Apply a readiness review before taking over a new or migrated service, with a checklist per category (observability, capacity, security, recovery, documentation and training) and blocking items distinct from recommended ones. Whoever takes the on-call duty runs at least one runbook in an isolated environment before the first shift.
5. Measure on-call health: pages per shift, outside working hours, time to acknowledge and resolve, the proportion of actionable alerts, recurrence of the same causes and team satisfaction. Use these numbers to prioritize eliminating toil and the fixes that remove the cause.
6. Review the rotation and the alerts every quarter and after each serious incident, and close the loop with the post-incident actions in [incident-response](../incident-response/SKILL.md).

## Delivery

Deliver the alert diagnosis (actionable, noise, without an owner), the proposed rotation and escalation, the missing runbooks, the handoff template, the readiness checklist with blocking items, the on-call health metrics and the prioritized actions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the on-call receives 40 alerts a week and 30 don't require action, downgrade the 30 to the dashboard, link each remaining alert to a tested runbook, set a 15-minute escalation and track the number of night pages over the next four weeks.

## Related skills

- [incident-response](../incident-response/SKILL.md) to run the incident when the alert fires.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) to create and route actionable alerts.
- [slo-and-error-budget](../slo-and-error-budget/SKILL.md) to alert on error-budget consumption.
- [release-readiness-review](../release-readiness-review/SKILL.md) for the readiness of a specific release.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
