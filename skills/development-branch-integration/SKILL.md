---
name: development-branch-integration
description: "Use when finishing a development branch through a pull request or a local merge and validating the resulting state. Use ao integrar mudanças por PR ou entre branches locais e verificar a limpeza."
---

# Finishing development branches and integrating changes

## Part 1 — Reading and planning

1. Read repository instructions and identify source and target branches, exact commits, and associated worktrees. Check local changes, untracked files, and commits without a remote reference.
2. Review the diff against the common base. Confirm that it matches the deliverable and identify required tests, branch dependencies, likely conflicts, and supported integration strategies.
3. For PRs, check branch protection, approvals, and checks required for the current commit. For local integration, confirm the destination and check whether it diverged since the last inspection.
4. Record the integration strategy, verification, and work that must be preserved before cleanup. For diagnosis requests, deliver the report and stop.

## Part 2 — Integration and validation

1. Respect repository hooks, including pre-commit and commit-msg, and commit message conventions. Address hook failures at their source and keep checks enabled. Run relevant checks on the state to be integrated. After a base change or conflict resolution, review introduced changes and rerun affected checks.
2. **Via pull request.** Prepare or update the PR as requested with the correct base, scope, and evidence. When merge is authorized, verify that checks and approvals match the current commit, use the expected strategy, and confirm the result on the target branch.
3. **Local integration.** Use a clean checkout or suitable worktree. Integrate using the project's strategy and preserve others' changes when resolving conflicts. Verify the resulting diff and tests on the target branch before publishing when in scope.
4. Before removing branches or worktrees, check for pending changes and confirm the deliverable is recoverable from the destination or a preserved ref. For squash and rebase, compare patch equivalence because commit SHAs can change. Remove only authorized resources and preserve outstanding work.
5. Deliver the PR or resulting commit, test results, publication status, and state of branches and worktrees.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When finishing a feature, update the branch from the base, integrate through the PR, test the merged state, and verify cleanup of the feature branch and worktree.

## Reference and related skills

- [Superpowers — Finishing a Development Branch](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch) for integration and cleanup options.
- [git-worktree-workflows](../git-worktree-workflows/SKILL.md) for isolated checkouts.
- [delivery-verification](../delivery-verification/SKILL.md) for final-state evidence.

In a partial installation, apply the equivalent minimum checks and record any pending work.
