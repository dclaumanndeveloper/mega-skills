---
name: release-readiness-review
description: Use when reviewing a release candidate, generating a release readiness report, or enforcing release criteria before a production deployment. Use também para revisar candidato a release, emitir parecer de prontidão e validar critérios antes de deploy.
---

# Release review

Issue a verdict for the requested candidate and environment. When the request includes CI, implement a required check that gates the real deployment path.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Identify the candidate and the policy

- Confirm the repository, commit, branch or tag, artifact identifier or digest, platform and environment. Use the existing release policy and record which criteria are mandatory. Keep preview and production in separate scopes.
- Use verifiable results from the candidate revision. If the deployment rebuilds the artifact, verify the result of the build actually intended for deployment. Mark evidence from another revision or environment as pending.
- Reuse the checks from [automated testing](../automated-regression-testing/SKILL.md) and the deploy flow for [Hostinger](../hostinger-auto-deploy/SKILL.md) or [Vercel](../vercel-auto-deploy/SKILL.md).

## 2. Review the evidence

| Criterion | Expected evidence |
| --- | --- |
| Build and tests | Successful build, identifiable revision and artifact, and required checks completed. |
| Security | Results of the required checks, pending findings assessed against the policy, and authorized exceptions with an expiry. |
| Configuration | Required variables present in the right environment and dependencies available, with secret values protected. |
| Database and migrations | Execution order, preconditions, compatibility during rollout and data recovery where applicable. |
| Deployment and rollback | Previous version identified, rollback procedure, smoke tests and criteria for halting or reverting. |

For each item, record the state, the evidence and the required action. Classify the verdict as **ready** when every mandatory criterion is met, **blocked** when any fails, and **pending verification** when mandatory evidence is missing and no failure is confirmed.

## 3. Implement the CI gate

- Use a check with a stable name and a result the CI can read. Make publishing or promotion depend on it. Failure, cancellation, no run or a pending verdict must block the deployment when the policy requires the check. Use minimal permissions and keep secrets out of untrusted code executions.
- Bind the verdict to the same commit, artifact and environment used in the deploy. Generate a new check when the candidate changes. Preserve the authorized process for exceptions and record who approved, the scope, the justification and the expiry.
- Inventory the automatic paths, including Git integration and external pipelines. On Vercel, use the platform's checks when available or make promotion of a prepared production deployment conditional on the CI result. On Hostinger, verify whether the hPanel automatic deploy honors the gate. When it does not, bring the authorized path into the CI or record that the protection remains pending.
- Validate one candidate that passes and one that fails or stays pending, confirming that publishing can only happen in the first case. Use a test environment when available. If access is missing, deliver the configuration and identify exactly which blocker still has to be enabled or verified.

## 4. Deliver

Summarize the verdict, the candidate, the environment, the evidence and the pending items, reporting blockers and gaps in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. State whether the CI integration was prepared or verified. The review can be run on demand under the same decision rules. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the tests passed on the previous commit but the current candidate changes a migration, record the verdict as pending until you have tests for the current revision and evidence about the migration's compatibility. The CI blocks the deployment of that candidate until the mandatory criteria are met.

## Related skills

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) to track delivery performance over the long term.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) for a service's operational readiness.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
