---
name: security-compliance-controls-and-evidence
description: "Use when mapping security controls to a framework such as SOC 2, ISO 27001, or PCI DSS, assessing gaps, collecting audit evidence, or automating access recertification campaigns (IGA). Use para mapear controles de segurança a frameworks como SOC 2, ISO 27001 ou PCI DSS, avaliar lacunas reunir evidências de auditoria ou automatizar campanhas de recertificação de acessos (IGA)."
---

# Compliance controls and evidence

Use this skill to **demonstrate that controls exist and operate**. See `../privacy-rights-and-consent-management/SKILL.md` for data subject rights and consent, `../security-audit-logging/SKILL.md` for technical audit trails, `../cloud-iam-least-privilege/SKILL.md` for cloud access, `../data-retention-lifecycle/SKILL.md` for retention, and `../cybersecurity-review/SKILL.md` for code review. Refer formal audit, certification, and legal determinations to qualified professionals.

## Part 1 — Review and diagnosis

1. Agree on the framework and scope with owners, including systems, environments, data, standard version, audit period, and report type. Record any scope assumptions.
2. Build a matrix with `Framework control | Requirement | Existing technical control or process | Owner | Evidence | Frequency`. Map a control to multiple requirements where applicable and identify controls that rely on people, such as access reviews, training, and vendor management.
3. Verify each control with current operational evidence such as configuration exports, change tickets, access reviews, scan results, logs, and restore tests. Classify it as met, partially met, missing, or not applicable and provide a rationale.
4. Prioritize gaps by risk and effort. Identify evidence that expires or requires recurring manual collection.

### Access assessment

For access recertification, establish the population, cutoff date and current access policy. Match HR assignments and role changes to the identity provider and effective application permissions using stable identifiers. Include local accounts, nested groups and direct grants. Record missing or stale sources.

For each account and resource, list grant origin, owner, current need, last use and expiry. Flag orphaned or inactive accounts, excessive privileges, expired grants and access retained from previous roles. Separate service and emergency accounts. Missing usage records alone do not justify revocation.

In **read-only mode**, deliver the matrix and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Keep systems untouched and evidence internal.

## Part 2 — Implementation and validation

1. Address technical gaps using the relevant skill for access, secrets, logs, retention, backup, or change management. Record the change as evidence.
2. Automate recurring collection where feasible, including configuration exports, access reports, and CI results. Store evidence with date, source, and integrity information in restricted storage. Exclude secrets and unnecessary personal data.
3. Establish missing processes with an owner, cadence, and records. Cover periodic access reviews, tested incident response, vendor management, and time-limited exceptions.
4. Run an internal review before the audit. Sample controls, verify that the evidence supports each claim, and replace stale evidence.
5. Record decisions and exceptions with owners and expiration dates. Update the matrix whenever systems or the standard change.

### Access recertification campaigns (IGA)

1. Schedule campaigns by risk and trigger reviews after role changes. Capture the initial population and assign each grant to a reviewer independent of the holder. Require an authenticated decision to retain, reduce or revoke, with rationale, deadline and exception expiry.
2. Configure reminders and escalate overdue items to a delegate or manager. Keep unanswered items open unless an explicit expiry rule applies. Route critical accounts and ownership conflicts to manual review.
3. Simulate changes and check impact. Automate only revocations covered by approved policy with complete, current data. Recheck the assignment and grant before acting. Reopen the decision if either changed. Apply changes at the source through the identity provider or application API. For SCIM, see [enterprise provisioning](../enterprise-sso-and-user-provisioning/SKILL.md).
4. Verify effective access at the destination after synchronization, including alternate groups and existing sessions. Record discrepancies and failures as pending. Retry idempotently. To recover mistakenly removed access, require fresh authorization and restore only the necessary permission.
5. In isolation, test a team transfer, missing response, incomplete source, sync failure, revocation and recovery. Confirm legitimate access remains. Deliver decision counts, outstanding items and dated before-and-after evidence per grant.

## Deliverables

Deliver the control matrix, status by requirement, prioritized gaps, collected evidence or collection procedure, and items requiring human or external auditor decisions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a periodic privileged access review, export the current administrator list, compare it with authorized personnel, record removals, and retain a dated report with the owner and next review date.

In a partial installation, apply equivalent minimum checks and record pending items.
