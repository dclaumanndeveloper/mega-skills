---
name: cybersecurity-remediation
description: Use when implementing and verifying fixes from a cybersecurity-review report covering code, vulnerable dependencies, or CVE findings. Use também para corrigir e verificar vulnerabilidades de código, dependências e CVEs apontadas em revisão de segurança.
---

# Vulnerability remediation

Use the `cybersecurity-review` report as input. Verify each finding against the current revision, fix the ones that apply and record the outcome per finding.

## 1. Confirm the findings

- Identify the report, the analyzed revision and the current SHA. Check each piece of evidence against the current code, configuration or lockfile. Preserve the user's local changes.
- Follow the report's priority. Revise the priority if the exposure or impact in the current checkout is different, and explain why.
- Record a finding as already fixed when its fix is present and verified. When evidence is missing, name the specific data or artifact that would confirm applicability and carry on with the independent fixes.

## 2. Apply the fixes

- For code findings, fix the cause at the point where the security rule must be enforced. Preserve legitimate behavior and cover the rule with local tests that check the expected results.
- For dependencies, use the fixed range published by the maintainer for the matching product and ecosystem. Use the project's package manager to update the manifest and lockfile as needed. For a transitive dependency, identify every relevant chain and prefer updating the direct dependencies that introduce it. Check all resolved instances of the package.
- When a fix is blocked, record the blocker. If a mitigation applies, record the residual risk and the condition to complete the definitive fix.

## 3. Verify and deliver

- Run the relevant tests and the available security checks. For dependencies, compare the resolved versions before and after against the affected range and check the generated lockfile. Review the final diff to confirm the scope of the change.
- Deliver a summary per finding with identifier, state, changed files, evidence and verification result. For dependencies, include the previous and new versions. State any checks that remain pending.

| State | Criterion |
| --- | --- |
| Fixed | Change applied and verified |
| Already fixed | Fix present before the edits and verified |
| Applicability ruled out | Current evidence shows the finding is outside the affected scope |
| Mitigated | Exposure reduced and residual risk recorded |
| Pending | Evidence, fix or verification still needed |

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an affected transitive dependency appears in two chains, update the matching direct dependencies as needed. Check in the lockfile that each resolution left the affected range, run the relevant tests and record the previous and new versions. If one chain is still affected, record the finding as pending and identify the remaining chain.
