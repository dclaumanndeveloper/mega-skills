---
name: delivery-verification
description: "Use when verifying code changes, pull requests, deployments, or published artifacts before reporting completion. Use ao verificar entregas de código, PRs, deploys ou artefatos publicados."
---

# Verifying deliveries before concluding

## Part 1 — Reading and planning

1. Read the request, the acceptance criteria and the project's instructions. List the expected deliverables, the applicable commit, PR, environment or version, and the entry point the user or consumer uses.
2. Tie each requirement to a check and an expected result. Reuse existing tests, commands, queries and checks. Identify the access, environment or authorization dependencies before running checks that have side effects.
3. For an audit or review, deliver the matrix of requirement, available evidence, result and gaps. Keep the checks free of code changes, deploys or publishing when the request is review-only.

## Part 2 — Execution and validation

1. For code and PRs, check the diff and the files against the acceptance criteria. Run the relevant checks on the final state of the change. Confirm that the remote checks match the delivery commit, including required steps and individual job results when needed.
2. For deploys, confirm the environment and the version actually active. Check the deploy state and exercise the appropriate entry point with a non-destructive check. When rollout is gradual, record the observed coverage and the promotion status.
3. For published artifacts, check the destination, name, version and contents. Verify the digest, signature or installation when the requirement or format calls for it. For deliveries with several destinations, record the results separately.
4. Read the outputs and tie each result to its requirement. If there is a recoverable failure within the authorized scope, fix it and repeat the affected checks. If a check depends on unavailable access, record the blocker and the alternative evidence obtained.
5. Deliver the results per requirement, with commands or links, the commit or artifact identity and the environment. Declare complete only the results the evidence supports, and state failures and pending checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before saying a deploy has finished, confirm that the published version is the expected one, run the health check and a main flow, and record what was verified and what was left unverified.

## Reference and related skills

- [Superpowers — Verification Before Completion](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) for requiring evidence before declaring completion. This skill adds per-requirement mapping and checks on PRs, deploys and artifacts.
- [release-readiness-review](../release-readiness-review/SKILL.md) for assessing readiness before publishing.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for preparing and publishing releases.

In a partial installation, apply the equivalent minimum checks and record what is pending.
