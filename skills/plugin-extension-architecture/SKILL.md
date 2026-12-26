---
name: plugin-extension-architecture
description: "Use when designing a host-managed plugin extension registry for third-party extensions, compatibility and contract versions, activation, upgrades, disabling and capability revocation. Use ao projetar pontos de extensão e o ciclo de vida de plugins, registro de extensões de terceiros no aplicativo hospedeiro, ativação e revogação de acesso."
---

# Plugin extension architecture

For authoring and packaging a concrete plugin against the host framework’s existing extension API, use [framework-plugin-development](../framework-plugin-development/SKILL.md).

## Part 1 — Reading and assessment

1. Identify which behaviors need extension points, who publishes plugins, and which invariants the host owns. Choose a representative extension point and define inputs, outputs, errors, ordering, and conflict resolution between extensions.
2. Define the manifest and extension interface contracts. Record the plugin identifier, version, supported contract versions, required capabilities, and activation scope. Specify behavior for missing, duplicate, or incompatible plugins and unavailable dependencies.
3. Classify how much the code is trusted, what data and resources it can access, and the impact of failure. Run plugins in-process only when their origin and effects are acceptable to the host. For third-party code that requires isolation, use a separate execution boundary that enforces permissions and limits outside the host process.
4. Plan registration, activation, upgrades, deactivation, and removal. Account for persistent state, scheduled tasks, and changes that have already taken effect. In read-only mode, deliver findings and the extension plan.

## Part 2 — Implementation and validation

1. Implement an extension registry and a reference plugin. Verify package identity, compatibility, and capabilities before activation. Expose only the public interface and authorized operations. Set concurrency, time, and resource limits and log failures per extension.
2. Keep registration separate from activation. Rehearse upgrades before routing calls to the new version. If the state format changes, document compatibility or a reverse migration and confirm recovery before cutover. If state rollback is impossible, keep the extension suspended until a compatible recovery is available.
3. On deactivation, stop new calls and scheduling. Have workers check the task's bound version and activation status at execution time, including tasks already reserved. Drain or reconcile in-flight work and verify effects already initiated before removing data or revoking access to dependencies. On failure, preserve core behavior or return the error defined by the contract.
4. Test registration, activation, upgrades, and deactivation. Cover incompatible versions, denied capabilities, initialization failures, execution timeouts, old tasks after deactivation, and rollback after state migration. Use `architecture-tests-and-module-boundaries` for dependency checks and `release-versioning-and-publishing` for artifact publication.

Deliver the extension contract, manifest, compatibility matrix, reference plugin or implementation plan, and test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Define extension points and a manifest with a contract version. Implement the lifecycle for installation, activation, upgrades, and deactivation, and verify that an incompatible plugin is rejected.

In a partial installation, apply the equivalent minimum checks and record pending work.
