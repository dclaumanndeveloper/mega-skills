---
name: security-testing-automation
description: "Use when adding or tuning automated security testing in CI, including SAST, DAST, secret scanning, and fuzzing, with triage of false positives and merge gating (e.g. SAST, DAST and secret scanning in CI, security scanner false positives, fuzzing in the pipeline). Use para configurar e ajustar testes de segurança automatizados no CI (SAST, DAST, varredura de segredos e fuzzing), com triagem de falsos positivos e bloqueio de merge (p. ex.: SAST, DAST e varredura de segredos no CI, falsos positivos do scanner, fuzzing no pipeline)."
---

# Security testing automation

This skill covers the **testing tools** that run in CI. Pipeline permissions and isolation live in `../ci-cd-workflow-hardening/SKILL.md`, manual review in `../cybersecurity-review/SKILL.md` and dependency advisories in `../dependency-update-automation/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Inventory languages, frameworks, exposed services and the current pipeline. Record which checks already exist (static analysis, secret scanning, DAST, fuzzing), where they run (PR, main branch, scheduled), what blocks the merge and who would triage the results.
2. Map each relevant risk to the right technique. SAST covers insecure patterns in code. Secret scanning covers credentials in history and in the diff. DAST exercises the running application in a test environment. Fuzzing covers parsers and complex inputs. Record what each tool does not detect.
3. Measure each tool's noise: run time, false-positive rate, accumulated old findings and rules the team already ignores. Confirm whether runs on fork PRs happen without access to secrets and whether there is an isolated, authorized target for DAST.

In **read-only mode**, deliver the matrix `risk | technique | tool and trigger | current coverage | gap` and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Add the tools incrementally, with pinned versions and versioned configuration. Run static analysis and secret scanning on every PR over the diff and on a schedule over the history. Run DAST and fuzzing in an isolated environment, with synthetic data and only against targets you are authorized to test.
2. Establish a baseline: record the existing findings with an owner and a deadline, and block the merge only for new findings above the agreed severity. Start in informational mode, measure the noise and only then make the check mandatory.
3. Define the triage. Every suppression requires a reason, an owner and a review date, lives in the repository and goes through review. Never disable a rule to get a green pipeline without recording the justification. Send confirmed findings to `../cybersecurity-remediation/SKILL.md`.
4. Treat secrets found as compromised: revoke and rotate according to `../secrets-and-credential-management/SKILL.md` before cleaning up the history, and keep CI reports and logs from exposing the value.
5. Validate that the checks work. Introduce a known defect on a disposable branch, such as a fake credential or an insecure pattern, and confirm that the tool detects it and that the merge is blocked. Confirm that a clean PR passes and that a fork run cannot access secrets. Track pipeline time, false positives and findings fixed per period.

## Delivery

Deliver the versioned tool configuration, the baseline, the blocking and suppression policy, the evidence from the detection tests and the plan for gradual rollout and rollback. Record languages, services and triggers still without coverage.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a repository with no static analysis, enable the tool in informational mode for two weeks, record the existing findings as a baseline and start blocking only new high-severity findings. Prove detection with a test insecure pattern on a disposable branch.

In a partial installation, apply the equivalent minimum checks and record what is pending.
