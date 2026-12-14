---
name: technical-documentation-and-maintenance
description: "Use when writing, auditing, or maintaining technical documentation for installation, contribution, and project maintenance, including governance files of open source projects. Use ao criar ou revisar documentação técnica, com guia de estilo e glossário, e validar instruções com o projeto, incluindo arquivos de governança de projetos de código aberto."
---

# Technical documentation and maintenance guides

## Part 1 — Reading and assessment

1. Identify the audience, their tasks, and the supported versions and platforms. Read the relevant guides, scripts, manifests, configuration, and CI checks.
2. For new documentation, map the reader's path from prerequisites to the expected outcome. For existing guides, identify outdated commands, broken references, implicit steps, and discrepancies with the code. Record the file, evidence, and impact for each finding.
3. Define the structure, the source of truth for repeated instructions, and the checks you can run. For audit requests, stop after delivering the report and proposed corrections.

## Part 2 — Implementation and validation

1. Create or update installation, contribution, and maintenance guides within scope. Organize by task and specify prerequisites, working directory, configuration, commands, and expected results.
2. Reuse project scripts and conventions. Preserve valid instructions and the author's voice when editing. Link to the source of truth to avoid duplication. Use fictional credentials and data in examples.
3. Validate installation and first steps in a clean clone or isolated environment using the published commands. Check examples, paths, anchors, links, and results. Record which platforms you tested and which steps require unavailable access or infrastructure.
4. For open source projects, verify governance files and processes. Check the project license against dependency requirements as described in `../dependency-license-compliance/SKILL.md`, along with `CONTRIBUTING`, the code of conduct, the security policy (`SECURITY`, see `../coordinated-vulnerability-disclosure/SKILL.md`), issue and PR templates, `CODEOWNERS` (see `../sensitive-code-ownership/SKILL.md`), and triage, review, and release processes. Present licensing options and decisions for the user to confirm. Leave license selection and copyright claims to the user.
5. Validate routine maintenance procedures in a suitable environment and describe prerequisites, effects, and success checks. When the task includes automation, add reference and example checks to existing CI.
6. Create a short style guide and a glossary of standard project terms. Use active voice, short sentences, and one step per instruction. Start with what the reader wants to accomplish and define unfamiliar terms. Before publishing, check the audience and goal, prerequisites, tested commands, terminology, links, fictional example data, and accessibility, including headings, alt text, and contrast.
7. For technical or scientific articles, cover the problem, method, results, and limitations. Cite verifiable sources and provide data, code, and versions for reproduction. Distinguish measurements from opinions and ask someone outside the work to review it.
8. Deliver the guides, a summary of changes, and evidence for each task. Record verification limits and where to update instructions when scripts or versions change.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When reviewing an installation guide, run every command from a clean clone, fix outdated steps and broken references, consolidate repeated instructions into one source, add missing prerequisites, and verify the first example end to end.

## Reference and related skills

- [Anthropic Skills — Doc Coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) for structuring content around reader needs.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for reproducible setup.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) for architectural diagrams and decisions.
- [editorial-content-production](../editorial-content-production/SKILL.md) for editorial content beyond technical documentation.
- [documentation-site-and-docs-as-code](../documentation-site-and-docs-as-code/SKILL.md) for the documentation site, navigation, versioning, and publishing.

In a partial installation, apply the equivalent minimum checks and record any pending work.
