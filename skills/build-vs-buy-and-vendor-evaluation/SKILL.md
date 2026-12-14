---
name: build-vs-buy-and-vendor-evaluation
description: "Use when deciding whether to build, buy, or adopt open source for a capability, and when evaluating vendors or tools: requirements, total cost, risks, security, exit strategy, and a recorded decision. Use para decidir entre construir, comprar ou adotar código aberto para uma capacidade e avaliar fornecedores ou ferramentas: requisitos, custo total, riscos, segurança, estratégia de saída e decisão registrada."
---

# Build versus buy and vendor evaluation

Use this skill to decide whether to build a capability or adopt an external solution. See [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) for technical comparisons, [dependency-license-compliance](../dependency-license-compliance/SKILL.md) for licenses, [cloud-migration-planning](../cloud-migration-planning/SKILL.md) for migration planning, [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) for compliance controls, and [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) for decision records. Identify where legal or procurement review is needed.

## Part 1 — Review and diagnosis

1. Describe the need, affected people, expected outcomes, and constraints such as time, budget, regulation, and integrations. Identify business differentiators. Building may make sense for differentiating capabilities, while buying or adopting may fit commodity needs.
2. List alternatives, including building, buying a product or service, adopting open source with or without commercial support, and maintaining the status quo. Include tools the team already uses.
3. Set weighted mandatory and desirable requirements before reviewing vendors. Define disqualifying criteria for security, data location, licensing, support, and stability.
4. Estimate three- to five-year total cost. Include licenses or hosting, implementation, integration, training, operations, maintenance, upgrades, and exit costs. Include ongoing staffing for an internal build.
5. Assess vendor or community maturity, dependency and lock-in, performance, scale, security and privacy, and continuity if the vendor ceases operating. Review data processing terms, certifications, and incident history.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Run a short proof of concept with predefined success criteria and representative real-world data and scenarios. Measure integration, performance, and effort independently of the vendor demo.
2. Score alternatives with the agreed weights, check comparable customer references, and confirm prices in writing, including increases, usage limits, and overage charges.
3. Review the contract with the responsible team. Cover service levels and remedies, data ownership and portability, subprocessors, audit rights, termination terms, and exit plans.
4. Plan the exit early. Determine how to export data, which components depend on the vendor, and what replacement would require. Isolate the integration behind a dedicated layer.
5. Record the context, options, criteria, outcome, accepted risks, owner, and review date. After adoption, compare actual cost, usage, and issues against the forecast.

## Delivery

Deliver the problem statement, weighted requirements, options comparison, total-cost assumptions, proof-of-concept results, risk assessment, exit plan, and decision record with a review date.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To select an authentication service, compare an in-house build, two vendors, and an open-source option on weighted requirements and five-year total cost. Test real workflows in a proof of concept, verify user export, and record the decision.

## Related skills

- [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) for technical comparisons.
- [dependency-license-compliance](../dependency-license-compliance/SKILL.md) for open-source licensing.
- [third-party-risk-management](../third-party-risk-management/SKILL.md) for ongoing monitoring after selection.
- [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) for vendor security and compliance requirements.
- [business-case-and-proposal-writing](../business-case-and-proposal-writing/SKILL.md) for turning the decision into a business case.

In a partial installation, apply equivalent minimum checks and record open items.
