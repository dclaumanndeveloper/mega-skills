---
name: infrastructure-security-policy-as-code
description: "Use when defining, testing, or enforcing infrastructure security policies against Terraform or OpenTofu plans. Use para versionar e validar controles de segurança de infraestrutura antes de aplicar mudanças."
---

# Security policy as code for infrastructure

## Part 1 — Reading and diagnosis

1. Identify the providers, modules, versions, environments, change paths and the evaluation tools already adopted. Map who can change the infrastructure, review the rules and approve exceptions.
2. Convert each requirement into a verifiable condition. Prioritize public exposure, encryption and administrative permissions according to the project. Record where it fits to verify code, plan, effective configuration or a combination of these sources.
3. For each rule, define the resources and actions covered, severity, expected evidence and the handling of missing, null, unknown or sensitive values. Identify changes made outside the pipeline and complementary controls for them.

In **read-only mode**, deliver the matrix `control | resource | evidence source | decision | gaps` and record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Version the rules in the existing mechanism or in a tool compatible with the plan. In each decision, report the rule and the affected resource without exposing sensitive values. For mandatory controls, block plans whose deciding attribute is still unknown or require an equivalent check before the protected change.
2. Test with synthetic allowed and denied plans, missing, null, unknown and sensitive fields, and creation, change, replacement and removal per the rule. Verify that an evaluation failure or incomplete input does not release a protected change.
3. Record exceptions with rule, resource, environment, justification, approver and deadline. Test that expired or out-of-scope exceptions do not release the plan. Protect the review of rules and exceptions in the repository.
4. Bind the evaluation and approval to the saved plan, its digest, commit, environment, state identity and rules version. Apply only the matching plan. If inputs, plan, state or rules change, generate and approve again. Protect the plan artifacts and their logs and serialize applies that share the same state.
5. Start in report mode where appropriate and compare decisions with the owners. Enable blocks in stages and validate in a disposable environment that an allowed plan proceeds and a denied or unreviewed one is stopped. Define how to detect changes outside the pipeline through the provider's controls and how to roll back the rules version with review.

## Delivery

Deliver the rules, test cases, CI integration, exception register and evidence of protection before deploy. Report resources, providers and change paths not yet covered.

See `../infrastructure-as-code/SKILL.md` for the plan and apply flow and `../ci-cd-workflow-hardening/SKILL.md` for pipeline permissions. In a partial installation, use the project's equivalent mechanisms.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To prevent public buckets, write a policy that evaluates the Terraform plan, test it with a plan that violates the rule and one that meets it and block the apply when the policy fails.
