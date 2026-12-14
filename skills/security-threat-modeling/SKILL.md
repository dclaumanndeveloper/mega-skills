---
name: security-threat-modeling
description: "Use when producing a repository-grounded threat model or implementing and validating its defensive controls. Use ao mapear ameaças e validar controles de segurança."
---

# Threat modeling and control validation

## Part 1 — Reading and modeling

1. Define the system, environment and data flows in scope. Read code, routes, contracts and deploy configuration. Use existing C4 diagrams as a starting point and check them against the project sources.
2. Map assets, entry points, actors, data flows and trust boundaries. Tie each flow to evidence and record what depends on configuration or remains uncertain.
3. For each threat, describe the asset, the boundary, the required condition, the consequence and the existing controls. Prioritize by impact and likelihood with a justification and attach a confidence level to each conclusion. Use conceptual scenarios and architecture evidence.
4. Deliver the updated diagram and a table with threat, evidence, priority, proposed control, owner and acceptance criterion. For diagnosis requests, finish with the report.

## Part 2 — Implementation and validation

1. Turn the priorities into verifiable controls. Reuse the project's authentication, authorization and secrets management. Prefer measures that reduce exposure and access to sensitive data.
2. Implement the controls within the authorized scope. Verify the requirements with policy and regression tests using fictitious accounts and data. Cover allowed and denied decisions, isolation and safe failure in the relevant integrations.
3. Update the model with validation evidence, pending controls and residual risk. Link architectural decisions and state when to review the model, such as when a public interface is opened or a trust boundary changes.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an upload service, draw the data flow and trust boundaries, list the threats by category, prioritize them and check in the code that the matching controls exist.

## Reference and related skills

- [OpenAI Skills — security-threat-model](https://github.com/openai/skills/blob/main/skills/.curated/security-threat-model/SKILL.md), a reference for scope, evidence and prioritization. This skill adds C4 integration and tracks controls through to validation.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) for diagrams and ADRs.
- [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) for fixes backed by evidence.

In a partial installation, apply the equivalent minimum checks and record what is pending.
