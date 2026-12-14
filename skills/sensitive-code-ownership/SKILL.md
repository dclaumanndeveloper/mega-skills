---
name: sensitive-code-ownership
description: "Use when auditing responsibility for security-sensitive code or updating and validating CODEOWNERS. Use ao mapear responsáveis pelo código sensível e corrigir a cobertura de revisão."
---

# Ownership of security-sensitive code

## Part 1 — Review and diagnosis

1. Identify the base branch and classify sensitive areas by content and project responsibilities. Include authentication, authorization, cryptography, secrets management, and publishing pipelines as applicable.
2. Read the effective CODEOWNERS file and service catalog. Apply the platform's syntax and precedence rules. Compare declared ownership with Git history and maintenance evidence, recording the period and sample limitations. Use historical activity as a lead and confirm ownership with the responsible team before assigning it.
3. Record uncovered paths, invalid owners or owners without review access, catalog discrepancies, and areas dependent on one person. Include evidence, impact, the team to consult, and acceptance criteria. For an audit, finish with the report.

## Part 2 — Implementation and validation

1. Update the effective CODEOWNERS file with confirmed teams. Preserve rules for other areas and order patterns according to platform precedence. Protect the ownership file itself when policy calls for it.
2. Verify syntax, team access, and effective rules for representative paths, including overlapping patterns. Check branch protection to distinguish requested reviews from required approvals. Change those settings only when authorized by the task.
3. Verify routing by analyzing changed paths or using an authorized test PR. Record which reviewers the platform requests, whether approval is required, and pending checks.
4. Deliver the changes, before-and-after coverage matrix, and cases still awaiting confirmation. Link the service catalog when it is the authoritative source of team ownership.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If authentication code has no designated reviewer, map sensitive files, update CODEOWNERS with confirmed owners, and verify that a PR modifying those paths requires their approval.

## Reference and related skills

- [OpenAI Skills — security-ownership-map](https://github.com/openai/skills/tree/main/skills/.curated/security-ownership-map) for Git history-based ownership analysis. This skill adds catalog integration, remediation, and review routing validation.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) to confirm service owners.
- [security-threat-modeling](../security-threat-modeling/SKILL.md) to identify boundaries and critical components.

In a partial installation, apply equivalent minimum checks and record pending items.
