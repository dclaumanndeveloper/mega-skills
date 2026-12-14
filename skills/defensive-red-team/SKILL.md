---
name: defensive-red-team
description: Use when reviewing application, API, and infrastructure controls from an adversarial perspective, or running tabletop exercises to evaluate incident detection, escalation, and recovery. Use também para revisão adversarial de controles de aplicação, API e infraestrutura ou exercícios de mesa de resposta a incidentes.
---

# Defensive red team

Evaluate whether controls protect critical assets and whether the team can detect, contain, and recover from a simulated incident. Use evidence reviews, defensive checks, and tabletop exercises.

## 1. Define scope

- Confirm services, environments, owners, time window, and objectives. For engagements governed by a written authorization, record scope, rules of engagement, emergency contacts, and data handling requirements. Identify critical data, dependencies, trust boundaries, and controls that need evidence.
- Prepare scenarios describing observed effects and expected decisions, such as unauthorized access to another tenant's data, an overprivileged service identity, an unavailable operator, or a recovery failure.
- Use authorized artifacts and synthetic data. Keep checks read-only unless planned defensive tests are authorized. Limit this assessment to defensive validation and tabletop exercises.

## 2. Review applications and APIs

- Use [cybersecurity-review](../cybersecurity-review/SKILL.md) to review code and configuration. Compare authentication, resource authorization, tenant isolation, and input validation with expected behavior.
- Verify integrations, service identities, secrets, permissions, and audit logs. Use existing functional tests or local tests of expected controls, such as denying a test account access to a resource owned by another tenant.
- Record the revision, file, rule, or test. State whether evidence confirms a gap, confirms the control, or leaves verification pending.

## 3. Exercise infrastructure and response

- Review diagrams, access policies, alert classification, and recovery procedures. Present fictional signals in sequence with timestamps, environments, and impact. Add a coordination problem such as an unavailable dependency or owner.
- Check whether the alert reaches the owner, triage has enough information, containment has an approver, and recovery is defined. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md), [incident-response](../incident-response/SKILL.md), and [backup-and-recovery](../backup-and-recovery/SKILL.md) to verify procedures.
- Measure acknowledgment and escalation times when observed. Label estimates and simulated decisions. Validate routing with synthetic signals and an authorized test destination.

## 4. Deliver a consolidated report

Include scope, scenarios, affected assets, sanitized evidence, and pending checks. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` per finding. Include owners where known and revalidation criteria, such as a configuration review, defensive test, or tabletop exercise. Route code and dependency corrections to [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md).

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Review API isolation tests and send a fictional alert about possible cross-tenant access. Verify whether the alert identifies the service and owner and whether procedures cover containment and impact assessment. Record evidence for access controls and observed exercise readiness.

In a partial installation, apply equivalent minimum checks and record pending items.
