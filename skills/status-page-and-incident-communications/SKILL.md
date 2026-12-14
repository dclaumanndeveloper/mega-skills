---
name: status-page-and-incident-communications
description: "Use when operating a service status page with components, subscriptions, incident updates, and scheduled maintenance. Use para operar páginas de status com componentes, assinaturas, incidentes e manutenções programadas."
---

# Status pages and incident communications

## Part 1 — Review and planning

Map public-facing components, dependencies, incident owners, subscribers and maintenance windows. Define component impact and incident lifecycle, publication authority, and the recovery communication cadence. In read-only mode, deliver the component mapping and workflow.

## Part 2 — Implementation and validation

1. Configure the status page and test subscription preferences, maintenance scheduling, time zones, and accessibility. Keep the page and emergency publishing path independent of the monitored service where feasible.
2. Correlate monitoring signals to component IDs and deduplicated drafts. Keep publication explicit and authorized, including subscriber notifications. Record actual scope, verified facts, next-update time and recovery evidence. Preserve a timeline of changes and avoid publishing internal identifiers or sensitive logs.
3. Exercise the workflow on a private test page: open a draft, update partial impact, schedule maintenance, verify recovery, and resolve. Confirm duplicate alerts and expired windows do not publish or notify twice. Deliver page configuration, draft workflow, permissions, and exercise evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Trigger a simulated regional outage, draft a status update for the affected component, and verify a duplicate alert does not notify subscribers again.

- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md)
- [incident-response](../incident-response/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
