---
name: skill-catalog-validation-and-maintenance
description: "Use when validating or maintaining an Agent Skills repository, its documentation, or installation workflow. Use ao conferir SKILL.md, catálogo, contagens, links e instalação de skills."
---

# Skill catalog validation and maintenance

## Part 1 — Review and diagnosis

1. Identify the reference branch, skill layout, catalog format, and supported agents. Read the README, installation commands, and contribution rules.
2. Compare SKILL.md paths with catalog entries. Identify missing skills, orphaned entries, duplicate paths, and discrepancies among category subtotals, their sum, and the file count.
3. Validate YAML frontmatter. Verify that the name matches the directory, the description explains when to use the skill, and relative links resolve. In a partial installation, note which related skills are unavailable.
4. Before approving a new skill, search related terms and synonyms across all categories. Compare candidate `SKILL.md` files by triggers, goals, workflow, and deliverables. Extend or consolidate an existing skill if scopes duplicate or overlap. Verify that a new skill documents the candidates compared and the gap it fills.
5. For content changes, use examples of in-scope and out-of-scope requests. Record which checks can run automatically and which require a live agent session. For audits, deliver only the diagnosis, evidence, and proposed fixes.

## Part 2 — Implementation and testing

1. Update the catalog entry alongside the skill. Recalculate section subtotals and compare the overall count with the actual inventory. Resolve path discrepancies even when counts match.
2. When the task includes automation, reuse existing CI and tooling. Parse YAML, verify that files and catalog entries correspond, and report the specific file, section, or reference that is incorrect. Distinguish deterministic local failures from unavailable external links.
3. Test installation in an isolated directory using the documented command and verify the installed files. For available agents, try representative requests and record observed results. When you can only verify installation, report agent execution as pending.
4. If a skill uses external materials, write the workflow in your own words, cite the reference, and verify the license before reusing content or code. Preserve required attribution.
5. After an authorized publication, verify the branch, reread the README, and compare the remote inventory with the catalog again. Deliver the changes, counts, checks run, and pending items.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before accepting a PR that adds a skill, verify that the directory and `name` match, the description explains when to use it, relative links resolve, the catalog entry and counts match the files, and the skill does not duplicate existing scope.

## Reference and related skills

- [Anthropic Skills — skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) for skill design, evaluation, and refinement. This catalog workflow adds inventory, subtotal, and installation checks.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) to integrate checks into CI.
