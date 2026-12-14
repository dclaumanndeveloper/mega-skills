---
name: dependency-update-automation
description: "Use when automating routine dependency updates or planning major-version migrations. Use ao configurar atualizações de dependências ou implementar migrações com mudanças incompatíveis."
---

# Automated dependency updates

## Part 1 — Reading and planning

1. Read the manifests, lockfiles, base images and CI action references. Identify the ecosystems, the existing Renovate or Dependabot configuration and who maintains each group of dependencies.
2. Inventory unsupported versions and coupled dependencies. Classify the updates by the impact seen in release notes, runtime compatibility and the contracts consumed. Identify what can be grouped and what needs individual review.
3. Define the frequency, PR limit, required checks and merge criteria according to the project's policy. For breaking changes, map the version sequence, the integration points affected and the rollback conditions.
4. Deliver the prioritized inventory, the update strategy and the acceptance criteria. For audit requests, stop at this step.

## Part 2 — Implementation and testing

1. Reuse the existing automation tool when it fits the scope. Configure the supported ecosystems and directories, limit the PR volume and group only updates that make sense to review together. Keep breaking updates in their own PRs.
2. For routine updates, regenerate the lockfiles with the project's package manager, review transitive changes and validate a clean install. Run the tests relevant to the dependency, including the image build or workflow validation where applicable.
3. For major versions of frameworks or languages, plan the migration as a project: read the guide and the list of breaking changes, advance one major version at a time, use the maintainer's automatic migration tools, keep the code working between steps (compatibility layers, flags) and measure test coverage, performance and size before and after. Follow the maintainer's migration guide, verify prerequisites and apply the necessary code or configuration changes. Update in stages when intermediate versions are mandatory. Validate the affected integrations, data compatibility and the rollback plan.
4. Respect branch protections and CI checks. Configure auto-merge only for classes authorized by the policy, with the required checks passing. Restrict the bot's permissions and keep registry credentials out of PRs and logs.
5. Test the configuration in dry-run mode when available. Validate the grouping, the separate opening of breaking changes and the behavior when CI fails. Deliver the changes, the evidence and the updates that remained pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To update a library with a breaking change, group the low-risk updates, migrate the major one in a separate PR with the necessary fixes and run the full suite before merging.

## Related skills

- [dependency-license-compliance](../dependency-license-compliance/SKILL.md) to verify license changes.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) to validate the effects of the updates.
- [dotnet-csharp-development](../dotnet-csharp-development/SKILL.md) for NuGet packages and .NET build settings.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
