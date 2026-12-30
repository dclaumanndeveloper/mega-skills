---
name: toolchain-and-version-manager-development
description: "Use when building toolchain or runtime version managers with project pins, automatic switching and offline installation. Use para criar gerenciadores de versões de compiladores e runtimes com seleção automática por projeto, isolamento e cache offline."
---

# Toolchain and version manager development

## Part 1 — Analysis and planning

1. Identify supported operating systems, architectures, ABIs, runtime constraints and compiler compatibility. Separate host tools from cross-compilation targets.
2. Define bundle identities, release channels and a deterministic selection order. Specify behavior for nested projects, missing pins, invalid versions and unavailable tools.
3. Map trusted registries, checksums, signing keys, offline storage and credential boundaries. Never let a project pin select an arbitrary executable or registry.
4. Plan side-by-side installs, atomic activation, rollback, cache retention, concurrent writers and removal of versions still referenced by projects.

In **read-only mode**, preserve installations, pins and environment settings and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Resolve an exact compatible release. Verify provenance and contents before activation. Stage in a private directory, validate paths and publish atomically.
2. Look up pins from the working directory upward. Avoid implicit downloads. Launch an absolute trusted executable and scope PATH and runtime variables to the child process.
3. Provide installation, update, pin, inspection, execution and removal commands. Preserve the previous version after updates. Keep offline restoration independent of network access.
4. Test nested projects, failed upgrades, missing versions, corrupted cache, modified executables and process isolation. Exercise each supported OS in CI and record untested architectures.
5. Verify compiler results using the selected runtime or standard library. Distinguish compiler upgrades from library-only changes.

## Executable reference

Keep the package manager, incremental compilation and compiler skills installed. In `scripts/` with Python 3.12 run `python -B test_toolchain.py`. From a disposable project invoke the absolute path to toolchain.py with Python.
Run `install 1.0.0`, `pin 1.0.0`, `current`, `run "base*2"` and `update 1.1.0`. Use pin to switch to an installed version. After `remove 1.0.0`, use `install 1.0.0 --offline`. Removal preserves downloads and leaves existing pins unchanged.
The nearest .mega-version selects a bundle. Each bundle copies the same local compiler and pairs it with an exact base package version. Use --registry with a trusted local index or HTTPS endpoint serving base. For private access use --private and MEGA_REGISTRY_TOKEN.
Use a private single-writer home, default ~/.mega-tools, with a separate --home per registry before the command. The demo compares installed scripts with trusted local originals and does not download executable code.

## Delivery

Deliver the CLI, compatibility matrix, selection rules, rollback steps, test evidence and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the three dependencies or adapt the package interface. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Run base*2 under 1.0.0 and expect 40. Update the parent to 1.1.0 and pin a child directory to 1.0.0. Confirm the parent returns 42 and the child still returns 40.

## Related skills

- [package-manager-development](../package-manager-development/SKILL.md)
- [package-registry-development](../package-registry-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
