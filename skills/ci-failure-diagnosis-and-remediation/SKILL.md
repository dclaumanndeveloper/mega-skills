---
name: ci-failure-diagnosis-and-remediation
description: "Use when diagnosing or fixing failed CI runs in GitHub Actions, GitLab CI, Azure Pipelines, or equivalent systems. Use ao investigar ou corrigir falhas em pipelines de integração contínua."
---

# CI failure diagnosis and remediation

## Part 1 — Reading and diagnosis

1. Identify the provider, commit, branch, event, run and matrix variant. On GitHub Actions, read the workflow, the reused actions and the job logs. On GitLab CI, follow includes and child pipelines. On Azure Pipelines, follow templates, stages, jobs and tasks.
2. Find the first causal failure in the dependency chain. Separate failed jobs from skipped or cancelled ones. Record the step, the relevant message and the run link, without copying secrets.
3. Compare with the last equivalent successful run. Check changes in code, lockfiles, runner images, permissions, cache, services and inputs. Tell build, test, configuration, infrastructure and external-outage failures apart, with evidence.
4. Deliver the confirmed cause or a supported hypothesis, the reproduction steps and the proposed fix. For diagnosis requests, stop after the report.

## Part 2 — Implementation and testing

1. Reproduce the step with the same command, versions and relevant inputs in a safe environment. If the failure depends on the runner or on credentials, use the logs and an equivalent authorized run. Record the differences that limit reproduction.
2. Fix the responsible layer and keep the required checks in place. For configuration problems, use the provider's validator when available. For intermittent problems, compare equivalent runs and explain when a retry is useful for diagnosis.
3. Run the applicable local checks and confirm the result in a CI run tied to the fixed commit, when access exists. Check the affected step and the dependent jobs. Avoid triggering publish or deploy steps outside the authorized scope.
4. Deliver the diagnosis, the changes and the links to the evidence. Report the local result, the CI result and any validation still pending separately.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a job fails only in CI, reproduce it with the same version and variables, compare the log with a green run, fix the cause (for example, an unpinned dependency) and confirm with a new full run.

## Reference and related skill

- [OpenAI Skills — gh-fix-ci](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci) for investigating checks and logs. This skill adds GitLab CI, Azure Pipelines and per-commit validation.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) for intermittent test failures.

In a partial installation, apply the equivalent minimum checks and record what is pending.
