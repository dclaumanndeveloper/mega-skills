---
name: framework-scaffolding-and-project-generators
description: "Use when building a create-* project generator for a framework with npm create, starter templates, feature selection and clean install tests. Use para criar instaladores de frameworks e geradores de projetos com templates, opções interativas e inicialização por um comando."
---

# Framework scaffolding and project generators

## Part 1 — Analysis and planning

1. Inspect manifests, exports, examples, workspaces, lockfiles and CI to detect framework architecture, Node versions, commands and public API. Generate consumer apps against the published version or supplied local package.
2. Define installer name, scope, entry command and compatibility matrix across generator, templates and framework. For an unscoped package, `npm create my-framework@latest` resolves to `create-my-framework`. Verify ownership before distribution.
3. Plan a working minimal starter and optional modules for JavaScript or TypeScript, database, ORM, authentication, Docker, tests and CI/CD. List files, dependencies, scripts, prerequisites and incompatible combinations for each choice.
4. Define prompts, defaults, flags, noninteractive mode, simulation and conflict handling. Specify when to install dependencies and initialize Git. Never modify existing repositories without authorization.

In **read-only mode**, preserve the project and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Create the `create-*` package with a bin executable, `#!/usr/bin/env node` shebang, executable permissions and templates included in files. Resolve assets relative to the installed package and destinations relative to the caller's working directory.
2. Implement prompts and equivalent automation flags. Without a terminal, validate options without waiting for input. Resolve the plan before writing. In `--dry-run`, list files, conflicts and commands without side effects.
3. Validate names, destinations and template paths. Block traversal, escaping symlinks and silent overwrites. Stage in a temporary directory and confirm before replacing files. On cancellation or failure, clean up only artifacts created by this run.
4. Compose modules deterministically. Generate package.json, configuration, entry point, README and a secret-free .env.example. Verify packaged dotfiles. Use compatible dependencies and never run migrations against live databases.
5. Honor explicit selection of npm, Yarn, pnpm or Bun. Otherwise check the invoking manager, packageManager and lockfile. Resolve conflicts before installation. Pass arguments without shell interpolation. Offer `--no-install` and `--no-git` and explain how to resume interrupted installation.
6. Run `npm pack --json` and test the executable from the .tgz in a clean environment outside the workspace. Configure CI for Windows, Linux and macOS. Cover supported managers, JS and TS, incompatible flags, cancellation, paths with spaces and reruns in occupied directories.
7. Install, build, test and start generated applications. Check the expected response and stop processes. Verify disabled features left no imports or dependencies. Record unexecuted scenarios.
8. Configure automated npm publishing for the generator with release-versioning-and-publishing. On framework updates, revalidate templates, version the generator when changed and test the next channel before promotion to latest. Leave previously generated projects untouched.

## Delivery

Deliver the package, templates, compatibility matrix, usage commands, workflow and evidence. In a partial installation, configure CI with an authorized protected event, tests, publication of the same validated package via OIDC where available and verification of version and channel. Without authorization use only `npm publish --dry-run`.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router or render locally with summary, evidence, severity, actions and limits. Verify files and report failures.

### Example

For a generator supporting TypeScript, test `npm create my-framework@latest shop -- --template ts --no-git`. Verify the project builds and the installer skipped Git initialization.

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [cli-design-and-development](../cli-design-and-development/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
