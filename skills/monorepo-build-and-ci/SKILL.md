---
name: monorepo-build-and-ci
description: "Use when organizing JavaScript, TypeScript, or polyglot monorepos and improving build and CI performance. Use ao estruturar monorepos e implementar cache, grafo de dependências e execução seletiva no CI."
---

# Monorepo organization and optimization

## Part 1 — Reading and planning

1. Read the structure of applications and libraries, the manifests, lockfiles, build configuration and CI workflows. Map direct, transitive and generated dependencies, including contracts and artifacts shared across languages.
2. Identify cycles, imports outside package boundaries and commands that depend on the local environment. Measure install, build and test times with cold and warm caches. Identify the CI's critical path.
3. Define the package boundaries, the official commands and the inputs and outputs of each task. Specify when changes to global files, tools or lockfiles must invalidate the cache or widen the tests.
4. Deliver the dependency map, the baseline metrics and an adoption plan with acceptance and rollback criteria. For audit requests, stop after the diagnosis.

## Part 2 — Implementation and testing

1. In JavaScript and TypeScript, reuse the existing package manager and lockfile. Configure the workspaces and declare internal dependencies in the manifests. Align TypeScript project references, type generation and build order when the stack uses those mechanisms.
2. In multi-language monorepos, preserve the native builds and make their inputs, outputs and cross-ecosystem dependencies explicit. Model client and contract generation as tasks that precede the consuming builds.
3. Chain tasks through the graph and cache only reproducible results. Include in the keys the sources, configuration, dependencies, tool versions and relevant variables, without recording secrets. Restrict writes to shared caches according to the workflow's trust level.
4. For selective execution in CI, use a valid Git base, include the transitive dependents and handle global changes, renames and deletions. When the base or the graph is insufficient, run the matching full set of checks.
5. Validate on a clean checkout and compare full and selective runs on representative changes. Test changes to shared libraries, generated contracts, lockfiles and global configuration. Compare times with cold and warm caches and verify that restoring artifacts produces the same expected result.
6. Deliver the development and CI commands, the task map and the measured results. Document cache diagnosis and the path to run all the checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a monorepo whose CI runs everything on every commit, build the dependency graph, run only the affected packages, use a build cache and compare time and coverage against the full run.

## Related skills

- [project-review-router](../project-review-router/SKILL.md) for selecting reviews by ecosystem.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) for regression checks in CI.

In a partial installation, apply the equivalent minimum checks and record what is pending.
