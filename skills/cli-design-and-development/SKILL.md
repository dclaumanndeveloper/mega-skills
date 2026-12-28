---
name: cli-design-and-development
description: "Use when creating or modernizing command-line tools for people, scripts, and agents. Use ao criar ou modernizar CLIs com contratos previsíveis e testes de instalação."
---

# Creating and modernizing CLIs

To build a project generator with npm create and configurable templates, use [framework-scaffolding-and-project-generators](../framework-scaffolding-and-project-generators/SKILL.md).

## Part 1 — Reading and planning

1. Identify tasks, supported platforms, distribution methods, and CLI consumers. For existing tools, inventory commands, flags, configuration, output formats, and exit codes used by scripts.
2. Define the command hierarchy, arguments, defaults, and precedence among flags, environment variables, and configuration files. Plan help, examples, and output for people and machines.
3. Map operations that change state and determine which require confirmation or a dry run. For breaking changes, document prior behavior, the transition, and affected consumers. For reviews, deliver the assessment and plan.

## Part 2 — Implementation and testing

1. Reuse existing parsers and interfaces where appropriate. For new CLIs, implement one complete workflow first. When modernizing, preserve established contracts and handle breaking changes through aliases, deprecation, or a new version as planned.
2. Implement help and argument validation. Write results to stdout and diagnostics to stderr. Keep JSON output stable and free of prompts, color codes, and progress bars. Document exit codes.
3. Support noninteractive use with explicit parameters. Return actionable errors for missing required information. A dry run should report planned effects without applying them. Protect credentials and enforce the planned confirmations for external effects.
4. Package and test installation in a clean environment. Invoke the real CLI and cover help, invalid input, JSON output, exit codes, interruption, and relevant partial failures. For existing CLIs, rerun commands used by current consumers.
5. Deliver the CLI, examples, migration instructions where applicable, and results by platform. Report unverified platforms and integrations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a deployment CLI, define `deploy`, `status`, and `rollback`; set precedence among flags, environment variables, and configuration files; provide readable defaults and `--json`; document exit codes; provide `--dry-run` for state changes; and test installation in a clean environment.

## Reference and related skills

- [OpenAI Skills — CLI Creator](https://github.com/openai/skills/tree/main/skills/.curated/cli-creator) for CLI design and implementation. This skill adds compatibility planning and installation and automation tests.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for packaging and publishing.

## Related skills

- [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md) for writing safe shell scripts.

In a partial installation, apply the equivalent minimum checks and record any pending work.
- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
