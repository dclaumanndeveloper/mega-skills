---
name: developer-onboarding-and-knowledge-transfer
description: "Use when onboarding people to a codebase or team, or transferring knowledge when someone leaves or a system changes hands: environment setup, documentation, first tasks, mentoring, and reducing key-person risk. Use para integrar pessoas a uma base de código ou equipe e transferir conhecimento quando alguém sai ou um sistema muda de mãos: ambiente, documentação, primeiras tarefas, mentoria e redução da dependência de pessoas-chave."
---

# Developer onboarding and knowledge transfer

This skill covers **onboarding people and retaining knowledge**. Use [agent-project-onboarding](../agent-project-onboarding/SKILL.md) for AI agents joining a repository, [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for reproducible setup, [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md) for documentation, [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) for service catalogs and owners, and [system-decommissioning](../system-decommissioning/SKILL.md) for retiring systems.

## Part 1 — Reading and assessment

1. Define the outcome for each milestone. Aim for a working environment on day one, a first production change in week one or two, and independent work in one area within 30 to 90 days. Assign someone to support the new team member.
2. Go through the current setup as a newcomer. Clone the repository, follow the documentation, and record failures, missing steps, access still needed, and unexplained terms. Measure the time to the first passing test.
3. Identify knowledge held by one person. Look for systems with no backup owner, undocumented decisions, manual procedures, personal credentials or access, and areas of the code that only one person changes.
4. For a departure or change of ownership, list systems, access, integrations, operational routines, contacts, and outstanding work. Record the handover deadline.

In **read-only mode**, report onboarding and knowledge risks using `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the project untouched.

## Part 2 — Implementation and validation

1. Provide one setup command or a short list of steps, with sample data. Test and date the getting-started guide. Ask the new team member to correct the guide on their first day so it stays current.
2. Create a system map with the architecture, key locations and workflows, a domain glossary, deployment instructions, and troubleshooting steps. Record important decisions in short notes.
3. Offer a 30-, 60-, and 90-day plan with small, real, low-risk tasks that cover coding, review, testing, and deployment. Assign a mentor to answer questions and schedule regular one-on-ones.
4. For handovers, capture walkthroughs with the current owner in recordings or in writing. Have the incoming owner perform real tasks while the outgoing owner observes. Close the handover only once the incoming owner resolves a simulated incident.
5. Reduce dependence on key people with scripts, tests, and runbooks, reviews by multiple people, on-call rotation, and ownership records as described in [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md).
6. Ask new team members what was missing or unnecessary and measure time to the first contribution to improve the process.

## Deliverables

Deliver the tested getting-started guide, system map, 30-, 60-, and 90-day plan, handover inventory of knowledge and access, record of fixed gaps, and measured time to the first passing test and first contribution.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When the only person familiar with the billing module is leaving, map the knowledge they alone hold and record walkthroughs of critical flows. Have the incoming owner perform a deployment and handle a simulated incident with guidance from the outgoing owner. Record the procedures in a runbook.

## Related skills

- [agent-project-onboarding](../agent-project-onboarding/SKILL.md) for AI agents starting work on the project.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for the environment a new team member uses on day one.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) to record who owns each system.
- [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) for the hiring process that precedes onboarding.

In a partial installation, apply the equivalent minimum checks and record any pending work.
