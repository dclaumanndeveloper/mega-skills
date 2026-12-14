---
name: agent-project-onboarding
description: "Use when configuring or migrating repository instructions for coding agents such as Codex, Claude Code, and Cursor. Use ao preparar um projeto para agentes ou migrar instruções entre eles."
---

# Repository onboarding for AI agents

## Part 1 — Reading and assessment

1. Identify the agents and versions in scope, the project root, and modules that require their own instructions. Read AGENTS.md, CLAUDE.md, Cursor rules, and other existing configuration. Consult each agent's documentation to confirm discovery, scope, and precedence.
2. Verify install, build, lint, and test commands against the code and CI. Identify conventions, permissions, integrations, and prerequisites. Record outdated commands, conflicting rules, and differences that affect migration.
3. Define which rules can be shared and which depend on the agent or directory. For a new setup, propose the minimum set of instructions. For a migration, map the source, destination, and features without an equivalent. For assessment requests, deliver the map and leave files untouched.

## Part 2 — Implementation and validation

1. Create or update the files each agent recognizes. Include the project map, verified commands, and specific guidance the agent needs to act. Link to project documentation for details and use directory-specific instructions where behavior differs.
2. During migration, preserve workflows for agents that remain in use and describe how the destination agent discovers shared and specific rules. Port integrations, tools, and permissions only when an equivalent is confirmed. Record differences and keep credentials out of tracked files.
3. Check the files, links, and commands. When the agent is available, start a fresh session with a representative task at the repository root and, where applicable, in a module with its own rules. Confirm which instructions loaded and whether the expected commands ran. Record static checks separately from observed tests for each agent.
4. Deliver the files, compatibility map, evidence, and outstanding work. Document which source to update when shared instructions change.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a repository with instructions for only one agent, create equivalent instructions for the others using the same build and test commands, resolve discrepancies, and confirm that each agent loads the intended file.

## Reference and related skills

- [OpenAI Skills — Migrate to Codex](https://github.com/openai/skills/tree/main/skills/.curated/migrate-to-codex) for migrating agent instructions and configuration.
- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md) for verified technical guides.
- [skill-catalog-validation-and-maintenance](../skill-catalog-validation-and-maintenance/SKILL.md) to validate skill installation and use.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) for onboarding people as well as agents.

In a partial installation, apply the equivalent minimum checks and record any pending work.
