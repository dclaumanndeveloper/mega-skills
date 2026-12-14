---
name: code-review-and-pr-feedback
description: "Use when reviewing a pull request or implementing and validating review feedback. Use ao revisar PRs ou aplicar e validar comentários de revisão."
---

# Code review and PR feedback resolution

## Part 1 — Review and diagnosis

1. Identify the base, current commit, PR goal, and acceptance criteria. Read the diff, related files, tests, and CI checks. Examine affected entry points and contracts.
2. Prioritize behavioral, data, and compatibility regressions and testing gaps. For each finding, record the file and line, triggering condition, consequence, and correction criterion. Distinguish evidence from hypotheses and list pending checks.
3. When feedback exists, read full threads and check each point against the current commit. Classify each as applicable, already addressed, out of scope, or awaiting clarification. Preserve context for comments on earlier revisions.
4. For review requests, deliver findings ranked by impact and report test status. Stop after the report.

## Part 2 — Implementation and validation

1. Apply relevant feedback with the smallest change that fixes the cause and preserves existing contracts. For conflicting feedback or scope changes, record the decision needed and continue with independent items.
2. Run relevant checks. Review the final diff and connect each adjustment to changed code and evidence. Record limitations when CI or the required environment is unavailable.
3. Draft a short response for each comment with the change, evidence, or rationale. Publish replies, resolve threads, or push commits only within the authorization given. Before resolving a thread, verify that the relevant commit addresses the comment.
4. Deliver an itemized summary with status, files, tests, and open items. If a subsequent review exists, confirm its status before declaring the PR approved or ready to merge.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Read the PR description and diff, rank findings by severity, and cite code evidence. When acting on feedback, apply the relevant requests, run the tests, and report the results for each comment.

## Reference and related skills

- [OpenAI Skills — GH Address Comments](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments) for identifying and responding to feedback. This skill adds initial review and per-comment validation.
- [ci-failure-diagnosis-and-remediation](../ci-failure-diagnosis-and-remediation/SKILL.md) for failing PR checks.

In a partial installation, apply equivalent minimum checks and record open items.
