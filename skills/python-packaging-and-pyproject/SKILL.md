---
name: python-packaging-and-pyproject
description: "Use when creating, fixing, or publishing a Python package or project configuration: pyproject.toml metadata, build backend, dependencies and extras, src layout, entry points, lockfiles, wheels and sdists, and release to an index (e.g. migrate setup.py to pyproject, pip install fails, ModuleNotFoundError after install, publish to PyPI). Use para criar, corrigir ou publicar um pacote ou projeto Python: metadados do pyproject.toml, backend de build, dependências e extras, layout src, pontos de entrada, lockfiles, wheels e sdists e publicação em um índice (p. ex.: migrar setup.py para pyproject, pip install falha, ModuleNotFoundError após instalar, publicar no PyPI)."
---

# Python packaging and pyproject

For Python language development, typing and async use [python-development-and-typing](../python-development-and-typing/SKILL.md).

This skill covers **how a Python project is described, built, and installed**. Use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for version policy and changelogs, [dependency-update-automation](../dependency-update-automation/SKILL.md) for keeping dependencies current, [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) for provenance of published artifacts, and [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for developer setup.

## Part 1 — Reading and planning

1. Identify whether the project is a library, an application, or a CLI, and which Python versions it supports. List the current files: `pyproject.toml`, `setup.py`, `setup.cfg`, `requirements*.txt`, `MANIFEST.in`, lockfiles, and the tool used to manage environments (pip, uv, Poetry, PDM, Hatch).
2. Reproduce the problem in a clean virtual environment: install the package from a built wheel, not from the source tree, and import it. Many `ModuleNotFoundError` and missing-data-file bugs only appear this way.
3. Read the metadata: name, version source, `requires-python`, dependencies with sensible lower bounds, optional dependencies (extras), license expression, entry points (`[project.scripts]`), and package discovery and data files.
4. Check the layout. Prefer a `src/` layout so tests import the installed package rather than the working directory. Note any import that works only because of the current directory or `sys.path` edits.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the project untouched.

## Part 2 — Implementation and validation

1. Declare the project in the standard `[project]` table and name the backend in `[build-system]` (`requires` and `build-backend`). Choose one backend and keep tool settings under `[tool.*]`. Remove `setup.py` logic that is no longer needed, and keep a shim only if a tool requires it.
2. Constrain dependencies by what the code needs. Libraries use ranges so they coexist with other packages. Applications pin exact versions through a lockfile or a compiled requirements file with hashes. Put development, test, and docs dependencies in extras or dependency groups, not in runtime dependencies.
3. Make package data and entry points explicit, and keep the version in a single source of truth, either static or derived from a tag.
4. Build with `python -m build` and inspect the sdist and wheel contents. Run `twine check` and confirm the license, README rendering, and that tests, secrets, and large files are excluded.
5. Test the wheel in a fresh environment on each supported Python version, including the command-line entry points. Run this in CI on a matrix.
6. Publish from CI using the index's trusted publishing or a scoped token, never a personal password. Publish to a test index first, tag the release, and record how to yank a bad version.

## Deliverables

Deliver the `pyproject.toml` and related changes, the build and install evidence from a clean environment, the supported Python matrix, the dependency policy (ranges or lock), and the release steps with rollback.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A library imports fine in the repository but raises `ModuleNotFoundError` after `pip install`. Move the code to `src/`, declare the packages in `pyproject.toml`, build the wheel, list its contents, install it in a fresh virtual environment, and run the tests against that installation in CI.

## Related skills

- [native-language-bindings-and-ffi](../native-language-bindings-and-ffi/SKILL.md) for native ABI boundaries between languages.

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for version numbers and release notes.
- [dependency-update-automation](../dependency-update-automation/SKILL.md) for automated dependency updates.
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) for signing and provenance of built artifacts.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for consistent local and CI environments.

In a partial installation, apply the equivalent minimum checks and record any pending work.
