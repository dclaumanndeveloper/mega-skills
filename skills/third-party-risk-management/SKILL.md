---
name: third-party-risk-management
description: "Use when managing ongoing third-party risk (TPRM) for contracted vendors, monitoring supplier evidence, reassessing criticality or verifying offboarding. Use para gerenciar riscos de terceiros (TPRM), reavaliar fornecedores contratados, monitorar evidências e verificar o desligamento."
---

# Ongoing third-party risk management

## Part 1 — Reading and diagnosis

1. For each contracted service, gather the contract, internal owner, integrations, processed data, processing locations, subcontractors, human and machine access and continuity dependencies. Verify sources and flag missing information.
2. Rate inherent risk by data sensitivity, privileges, outage impact and difficulty of replacement. Apply approved organizational criteria and explain the rating. Separately assess residual risk after verified controls.
3. Compare obligations with current evidence. Check issuer, scope, period, exceptions and validity of certificates and reports. A certificate for another service does not establish coverage. Check incident notice deadlines and data return or deletion obligations.

In **read-only mode**, deliver the inventory and risk register as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not contact third parties or change access.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and testing

1. Implement a record per vendor and service in the existing system with criticality, protected evidence, owner, open items, decision and next review. Restrict document access and retain only necessary data.
2. Schedule reassessments by criticality and reminders before expiry. Reopen reviews after incidents or changes in subcontractors, scope or privileges. Group duplicate alerts and escalate overdue items to the risk owner.
3. Compare effective access with contractual needs. Assign remediation, deadline and verification evidence to each gap. Record risk acceptance only from an authorized decision maker with an expiry date. Do not automatically suspend critical services over missing paperwork.
4. On authorized exit, confirm service continuity and data transfer. Revoke accounts, integrations and keys, verify denial at source and destination and obtain evidence of return or deletion. Record legal retention exceptions with deadlines and owners.
5. Simulate expired certificates, out-of-scope evidence, subcontractor changes and partial revocation. Verify escalation without duplicates and block closure while residual access or unaddressed obligations remain.

Deliver the updated risk register, decisions, tests, configured alerts and outstanding items with owners and dates.

### Example

When a payroll vendor changes subcontractors, reopen the vendor review, check processing locations and confirm the previous provider lost access before closing the transition.

## Related skills

- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) for initial selection.
- [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) for access recertification and compliance evidence.

In a partial installation, apply the equivalent minimum checks and record what is pending.
