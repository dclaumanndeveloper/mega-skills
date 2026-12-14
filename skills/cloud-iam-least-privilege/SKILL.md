---
name: cloud-iam-least-privilege
description: "Use when reviewing effective AWS, Azure, or Google Cloud IAM access and narrowing grants safely. Use para revisar acessos efetivos de IAM na nuvem e aplicar menor privilégio sem interromper operações necessárias."
---

# Least privilege in cloud IAM

## Part 1 — Reading and diagnosis

1. Inventory accounts, subscriptions, projects, groups, roles, service identities, federation and cross-environment access. Use read access and native tools to collect policies and usage evidence.
2. Trace the effective permission of each case with the provider's rules. Consider inheritance, resource policies, denies, organizational boundaries and delegation or impersonation. Record what the analyzer or simulator does not cover.
3. Relate permissions to tasks and owners. Use activity history to prioritize the review and validate rare routines separately, such as closing, restoration and emergency. Define a matrix of allowed and denied actions and resources, including access across accounts or projects.

In **read-only mode**, deliver the inventory, the evidence and the prioritized plan. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Version the policies in the existing infrastructure-as-code flow. Reduce scope by action, resource and supported condition. Separate human access from service identities and prefer temporary grants for administrative operations where supported.
2. Compare before and after with native analyzers. Confirm the result in an isolated environment with test identities and disposable resources. Verify the operations needed, the expected denials and residual access through groups, inheritance or resource grants.
3. Validate emergency access through an independent path before reducing administrative roles. Rehearse strong authentication where supported, approved scope and duration, usage logging and revocation or expiry. Preserve an authorized identity to roll the change back.
4. Apply in stages, starting with a limited set of identities. Watch for unexpected denials and test scheduled jobs and new and existing sessions according to propagation and credential validity. Use agreed stop criteria and confirm effective access after each stage.

## Delivery

Deliver the effective access matrix, the policy diff, the test results and the rollback procedure. Document visibility gaps and exceptions with an owner and a review deadline.

See `../secrets-and-credential-management/SKILL.md` for credentials and `../ci-cd-workflow-hardening/SKILL.md` for deploy identities. In a partial installation, use the provider's native controls and the practices already adopted in the project.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a role with administrative access used by a backup job, survey the actions actually used, create a policy restricted to them, apply it in a test environment and confirm that the backup keeps working.
