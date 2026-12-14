---
name: git-worktree-workflows
description: "Use when developing features and fixes in parallel or reviewing and testing pull requests in isolated Git worktrees. Use ao desenvolver em paralelo ou revisar PRs com Git worktree."
---

# Parallel work with Git worktrees

## Part 1 — Reading and planning

1. Read repository instructions and inspect the current checkout, branches, remote refs, and registered worktrees. Identify local changes and branches in use, and preserve existing work.
2. Define the base revision, directory, and purpose. For implementation, create a dedicated branch from the verified base. For read-only review, use the exact PR commit in detached mode where appropriate.
3. Identify dependencies, variables, ports, local services, and databases that could collide. Determine minimum setup and baseline tests. For planning requests, deliver the proposed base, directory, and resources requiring isolation.

## Part 2 — Implementation and validation

1. Create the worktree in an unused path following project conventions. Verify directory, commit, and branch before editing or running commands. For PR review, verify the checkout matches the presented commit.
2. Prepare dependencies with project commands and use separate ports, databases, or namespaces for concurrent work. Run baseline checks and record preexisting failures.
3. Implement and test changes on the isolated branch. For PR review, inspect the diff against the base and run relevant tests. If edits are needed, use a dedicated branch and preserve the reference commit.
4. Report the path, branch or commit, and results. Before removal, check modified and untracked files, unpreserved commits, and running processes. Use normal Git removal when authorized and retain worktrees with pending work.

## Deliverables

Deliver worktrees created or removed, branch status, test results in each checkout, and any unintegrated work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Review a PR in a separate worktree at its revision, run tests there, and remove the worktree after review while keeping the active development checkout intact.

## Reference and related skills

- [Superpowers — Using Git Worktrees](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) for directory selection and baseline checks. This skill adds review by exact PR commit and local-service isolation.
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md) for reviews and feedback.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) for environment setup.
- [development-branch-integration](../development-branch-integration/SKILL.md) for integrating branches.

In a partial installation, apply the equivalent minimum checks and record any pending work.
