---
name: user-acceptance-testing
description: "Use when business representatives need to validate a release candidate with realistic workflows and record formal acceptance, conditional acceptance, or rejection. Use para conduzir homologação com usuários e registrar a decisão de aceite do negócio."
---

# User acceptance testing

## Part 1 — Review and planning

1. Identify the release candidate, what changed, the business owner authorized to sign off, and representatives of affected roles. Agree on the environment, build, test accounts, and synthetic or approved test data.
2. Turn business requirements into scenarios with a named reviewer, starting state, task, observable outcome, and linked acceptance criterion. Cover critical workflows, relevant exceptions, and handoffs between roles. Define which scenarios must pass and who can accept exceptions.
3. Agree on criteria for acceptance, conditional acceptance, or rejection, and when a new build requires retesting or renewed sign-off. For planning-only requests, deliver the scenario matrix and unresolved decisions.

## Part 2 — Run and record acceptance

1. Have designated representatives run the scenarios in the test environment. Record the build, environment, role, result, and sanitized evidence for each scenario. Mark blocked or unrun cases explicitly and record who must resolve them.
2. Send defects to [qa-planning-and-exploratory-testing](../qa-planning-and-exploratory-testing/SKILL.md) for triage. Retest the affected scenarios on the corrected build and record which earlier results remain valid.
3. Ask the authorized business owner to record acceptance, conditional acceptance, or rejection for the specific build. For conditional acceptance, record the accepted limitation, mitigation, owner, deadline, and follow-up verification. If no decision is recorded, report sign-off as pending.
4. Deliver the scenario matrix, evidence, open defects, and signed-off decision or pending status to [release-readiness-review](../release-readiness-review/SKILL.md).

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a new invoice approval workflow, have a requester and a finance approver confirm that a submitted invoice reaches the correct approver and that a returned invoice can be corrected and resubmitted. Record the finance owner's decision for the tested build.

In a partial installation, use the project's equivalent triage and release review processes and record pending items.
