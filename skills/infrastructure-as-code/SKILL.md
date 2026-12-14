---
name: infrastructure-as-code
description: "Use when provisioning, importing, or reviewing infrastructure with Terraform or OpenTofu across Hostinger VPS, Vercel, AWS, Azure, or Google Cloud (e.g. Terraform or OpenTofu, convert hand-made cloud setup to code, import existing resources, configuration drift). Use também para provisionar, importar, revisar e detectar desvios de infraestrutura como código com Terraform ou OpenTofu (p. ex.: Terraform ou OpenTofu, transformar infraestrutura criada à mão em código, importar recursos, desvios de configuração)."
---

# Infrastructure as code

Implement versioned configuration to create new environments or adopt existing resources. Use Terraform or OpenTofu according to the stack already adopted and review the plan before applying.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Detect the stack and scope

- Identify the CLI, versions, modules, providers, backend and pipelines. Confirm the target account, organization, project, region and environment. Reuse the existing conventions and pin compatible versions and their checksums through the lockfile.
- Consult the catalog and the providers' documentation for the version in use. Confirm support for reading, provisioning and importing each resource. Identify who is responsible for shared resources.
- Separate environments with the mechanism already adopted, with isolation of access and state. Configure a protected remote backend, versioning and locking when supported. Restrict access to the state and the plans, which may contain sensitive values.

| Target | Scope to verify |
| --- | --- |
| Hostinger VPS | Resources exposed by the provider or the supported API. For configuration inside the machine and for deploying the application, use the existing tool and [hostinger-auto-deploy](../hostinger-auto-deploy/SKILL.md) when relevant. |
| Vercel | Team, project, domain and settings supported by the provider. Use [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md) to publish the application. |
| AWS | Account, regions and resources such as VPC, compute, database and storage. |
| Azure | Tenant, subscription, resource groups and the services used. |
| Google Cloud | Organization, project, region, enabled APIs and the services used. |

For capability unavailable in the provider, document the dependency or use a separate official integration when appropriate. Avoid managing the same resource through two flows.

## 2. Create or import

- In new environments, model the required resources and their dependencies. Define inputs, outputs and defaults consistent with the project. Use least-privilege credentials and short-lived CI identities when available.
- For adoption, inventory the current IDs and configurations without changing them. Write the resource blocks and prefer import blocks when supported. Before changing existing state, confirm the backend, the resource's identity and the address mapping. Preserve a recovery point of the state according to the backend.
- After planning the import, review additional changes and adjust the configuration until the adopted resources stay as expected. Use declarative moves for renames when supported. Investigate drift and replacements before assigning control to the new configuration.

## 3. Plan, apply and verify

- Run formatting, an initialization suited to the environment, validation and the plan. Report creations, changes, replacements and removals, with impact, relevant cost and dependencies. Treat an unexpected change of identity, region or target as a reason to stop.
- In CI, separate validation from apply, protect credentials and serialize operations on the same state. Tie the run to the commit, backend, environment and plan reviewed. Regenerate the plan if the state, configuration or target changes. Protect plans and logs from improper access.
- Detect drift between the code and the real environment with periodic read-only plans (for example, `plan -detailed-exitcode` in a scheduled CI), classify each difference as an improper manual change, a legitimate change to bring into the code or a resource outside control, and alert whoever is responsible. Do not reapply to "fix" the drift without reviewing the plan and the authorization, and restrict manual changes to recorded emergencies.
- Apply only within the authorization for that environment and change. Explicitly confirm destructive removals or replacements. Verify the observed state, health and connectivity of the resources after applying. If there is a partial failure, check the state and the provider and generate a new plan before repeating.
- Deliver the code, run instructions, plan evidence and the state of the apply per environment, reporting deviations and risks in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. For rollback, describe the compensating changes and the data recovery when needed. Use [backup-and-recovery](../backup-and-recovery/SKILL.md) to restore data. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To adopt an existing database, confirm the ID and import it into the correct resource address. Review the plan to find attributes that would cause a replacement. Adjust the configuration until the adoption preserves the instance and validate the following plan before proposing changes.

## Related skills

- [infrastructure-security-policy-as-code](../infrastructure-security-policy-as-code/SKILL.md) to apply security policies as code.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
