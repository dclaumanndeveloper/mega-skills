---
name: security-compliance-controls-and-evidence
description: "Use when mapping security controls to a framework such as SOC 2, ISO 27001, or PCI DSS, assessing gaps, and collecting audit evidence. Use para mapear controles de segurança a frameworks como SOC 2, ISO 27001 ou PCI DSS, avaliar lacunas e reunir evidências de auditoria."
---

# Compliance controls and evidence

Use this skill to **demonstrate that controls exist and operate**. See `../privacy-rights-and-consent-management/SKILL.md` for data subject rights and consent, `../security-audit-logging/SKILL.md` for technical audit trails, `../cloud-iam-least-privilege/SKILL.md` for cloud access, `../data-retention-lifecycle/SKILL.md` for retention, and `../cybersecurity-review/SKILL.md` for code review. Refer formal audit, certification, and legal determinations to qualified professionals.

## Part 1 — Review and diagnosis

1. Agree on the framework and scope with owners, including systems, environments, data, standard version, audit period, and report type. Record any scope assumptions.
2. Build a matrix with `Framework control | Requirement | Existing technical control or process | Owner | Evidence | Frequency`. Map a control to multiple requirements where applicable and identify controls that rely on people, such as access reviews, training, and vendor management.
3. Verify each control with current operational evidence such as configuration exports, change tickets, access reviews, scan results, logs, and restore tests. Classify it as met, partially met, missing, or not applicable and provide a rationale.
4. Prioritize gaps by risk and effort. Identify evidence that expires or requires recurring manual collection.

In **read-only mode**, deliver the matrix and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Keep systems untouched and evidence internal.

## Part 2 — Implementation and validation

1. Address technical gaps using the relevant skill for access, secrets, logs, retention, backup, or change management. Record the change as evidence.
2. Automate recurring collection where feasible, including configuration exports, access reports, and CI results. Store evidence with date, source, and integrity information in restricted storage. Exclude secrets and unnecessary personal data.
3. Establish missing processes with an owner, cadence, and records. Cover periodic access reviews, tested incident response, vendor management, and time-limited exceptions.
4. Run an internal review before the audit. Sample controls, verify that the evidence supports each claim, and replace stale evidence.
5. Record decisions and exceptions with owners and expiration dates. Update the matrix whenever systems or the standard change.

## Deliverables

Deliver the control matrix, status by requirement, prioritized gaps, collected evidence or collection procedure, and items requiring human or external auditor decisions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a periodic privileged access review, export the current administrator list, compare it with authorized personnel, record removals, and retain a dated report with the owner and next review date.

In a partial installation, apply equivalent minimum checks and record pending items.
