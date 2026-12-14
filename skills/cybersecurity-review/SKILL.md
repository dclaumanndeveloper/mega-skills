---
name: cybersecurity-review
description: Use when reviewing code or a pull request for security vulnerabilities, checking project dependencies for affected versions, or triaging CVE and security advisories. Use também para revisão de segurança, vulnerabilidades em código ou PR, auditoria de dependências e triagem de CVEs.
---

# Security review

Review the code, check the dependencies and investigate CVE alerts, in that order. Each conclusion must state the available evidence and the recommended action.

**Execution mode:** this skill is read-only: do not edit code, dependencies or configuration. Deliver the report and hand fixes, when authorized, to [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md).

## 1. Review code or a PR

- Identify the revision analyzed. In a PR, compare against the base and read the context of the changes. State whether each finding was introduced by the PR, is pre-existing or has an undetermined origin.
- Examine authentication, authorization, input validation, database queries, handling of secrets and sensitive data, and security configuration according to the scope of the change.
- For each finding, cite the file and line, describe the impact, state the observed conditions and propose a fix. Keep credentials and sensitive data confidential.

## 2. Check dependencies

- Use manifests and lockfiles to identify the ecosystem, the package name and the resolved version. Record whether each affected dependency is direct or transitive and, when there is evidence, whether it is part of the production environment.
- Use the available audits and databases such as [OSV](https://osv.dev/) and the [GitHub Advisory Database](https://github.com/advisories) to find advisories. Carry the alerts found into step 3.
- When only a declared range exists, record the installed version as unknown. State the information needed to confirm whether the dependency is affected.
- In hybrid monorepos, audit every ecosystem present in the repository (JS/TS, Python, Go, Java/.NET, Docker and so on) from all manifests, lockfiles and `Dockerfile`s, even when the request or diff focuses on a single directory. Check the CI workflows (`paths`, `paths-ignore`, per-package filters or conditional matrices) to confirm whether security or dependency audits of ecosystems with no diff are being skipped, and record coverage gaps as a finding.
- In an offline environment, or when the external scanner or database is unavailable (`npm audit`, `pip-audit`, `trivy` and so on), finish the local inspection of manifests and lockfiles and record each pending check (ecosystem, missing tool or source, and the command or query needed) with the state `pending verification`, without inferring that no vulnerability exists.

## 3. Investigate CVE alerts

| Source | Use |
| --- | --- |
| Official maintainer or vendor advisory | Confirm the product, affected and fixed versions, exposure conditions and backported fixes |
| [CVE Program](https://www.cve.org/) | Check the identifier and the record state, including rejected records |
| [NVD](https://nvd.nist.gov/) | Look up severity, affected configuration and additional references |
| [OSV](https://osv.dev/) and [GitHub Advisory Database](https://github.com/advisories) | Cross-reference identifiers and ecosystem-specific ranges |
| [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Check whether known exploitation is recorded in the catalog |

- Group aliases such as CVE and GHSA to avoid duplicates. Compare the resolved version with the published ranges and check the exposure conditions using the available code and configuration.
- When sources disagree, record each source's ranges and the query date. Give precedence to the official advisory that matches the exact product, ecosystem and distribution. State the uncertainty when that match stays open.
- Absence from the KEV leaves exploitation open. If a source is unavailable, state the pending query. Base the triage on project evidence and published advisories.

## Deliver the report

Summarize the scope, the coverage per ecosystem and the three steps in the order executed. Report each finding in the minimum schema `Severity | Origin | Evidence | Applicability/State | Recommended action`, stating the impact and, for external alerts, the identifiers, official links and query date. Prioritize fixes by observed exposure, impact and known exploitation, recording limitations, pending checks and what to revalidate after fixing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example of triage

The official advisory lists the version resolved in the lockfile as affected. The NVD range disagrees, so record both and use the maintainer's range for this package. Applicability to the version is confirmed and production exposure stays undetermined until the configuration is checked. Recommend the fixed version given by the maintainer and confirm the new resolution in the lockfile after the update.

## Related skills

- [smart-contract-development-and-security](../smart-contract-development-and-security/SKILL.md) for reviewing smart contracts.

In a partial installation, apply the equivalent minimum checks and record what is pending.
