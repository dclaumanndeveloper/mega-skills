---
name: reproducible-development-environments
description: "Use when standardizing native or containerized development environments. Use ao configurar ambientes reproduzíveis em Windows, macOS e Linux ou com Dev Containers e Docker Compose."
---

# Reproducible development environments

## Part 1 — Reading and planning

1. Read the manifests, lockfiles, scripts, CI configuration, and setup documentation. Identify runtimes, compilers, tools, local services, ports, migrations, and sample data.
2. Record supported operating systems, shells, and architectures. Compare native, containerized, and CI environments. Identify differences in versions, permissions, paths, variables, and globally installed dependencies.
3. Specify the source for each version and dependency list, the minimum prerequisites, and the setup, run, and test commands. Document which credentials are required or optional and how to supply them without committing them.
4. Deliver the inventory, the manual steps that can be automated, and the validation criteria for a clean clone. For review requests, stop after the assessment.

## Part 2 — Implementation and testing

1. Reuse the project's package managers and commands. Declare tool versions in tracked files and install dependencies from the lockfile. Align versions across local environments, containers, and CI where the stack permits.
2. For native setup, check tools, versions, and error messages on supported Windows, macOS, and Linux platforms. Automate repeatable steps using existing shells and validate paths with spaces and differences in permissions. Offer WSL explicitly where applicable.
3. For containerized setup, configure Dev Containers and Docker Compose around the services the project needs. Specify image versions, the development user, volumes, and ports. Add health checks and wait for required services before running migrations or tests.
4. Provide a configuration example with development values and explain how to inject secrets. Keep local databases, volumes, and credentials separate from shared environments. Use sample data and make initial setup repeatable without duplicating records.
5. Validate from a clean clone. Run setup twice, start the application, check service connections, and run basic tests. Check how setup behaves with occupied ports and missing dependencies. Record tested platforms and any still pending.
6. Document the steps from cloning to the first run, how to update dependencies, and how to stop services. Explain which cleanup commands remove local data before suggesting them.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a project that only runs on one machine, pin versions in the lockfile and in `.tool-versions`. Define a development container with the database and migrations, document one command to set up, run, and test the project, and validate it on a clean system and in CI.

## Related skills

- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md) for workspace setup and CI alignment.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) for onboarding that relies on this environment.
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) for Python dependency declaration, lockfiles, and clean installs.

In a partial installation, apply the equivalent minimum checks and record any pending work.
