---
name: project-review-router
description: Use when routing a project review, selecting and ordering skills by stack and review phase (pre-PR, pre-release, security/data audit, hybrid monorepo), or orchestrating a multi-skill audit. Use também para rotear revisão de projeto, selecionar e ordenar skills por stack ou fase (pré-PR, pré-release, auditoria de segurança e dados, monorepo híbrido).
---

# Project review router

Detect the stack, scope, and phase of the request to select and order the smallest applicable set of skills before starting the review.

**Execution mode:** For review or audit requests, work in read-only mode. Deliver a diagnosis and prioritized plan. Switch to implementation only when the request explicitly authorizes changes.

## 1. Detect the stack, scope, and phase

- Inspect manifests, lockfiles, ORMs, `Dockerfile` and Compose files, CI workflows, gateways, brokers, and AI code to map all active ecosystems (JS/TS, Python, Go, Java/.NET, Docker, databases, and queues). Inventory each app, service, and package separately in hybrid monorepos.
- Classify the phase and objective as **pre-PR**, **pre-release**, **security and data audit**, **hybrid monorepo / broad review**, or **implementation/remediation** when explicitly authorized.

## 2. Select and order skills by profile

| Profile | Base skill order |
| --- | --- |
| Pre-PR | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [api-contract-compatibility](../api-contract-compatibility/SKILL.md) -> [orm-schema-validation](../orm-schema-validation/SKILL.md) (if the project uses an ORM or migrations) -> [automated-regression-testing](../automated-regression-testing/SKILL.md) |
| Pre-release | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) -> [ci-cd-workflow-hardening](../ci-cd-workflow-hardening/SKILL.md) -> [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) -> [vulnerability-status-and-vex](../vulnerability-status-and-vex/SKILL.md) -> [dependency-license-compliance](../dependency-license-compliance/SKILL.md) -> [zero-downtime-schema-migrations](../zero-downtime-schema-migrations/SKILL.md) -> [api-contract-compatibility](../api-contract-compatibility/SKILL.md) -> [release-readiness-review](../release-readiness-review/SKILL.md) |
| Security and data audit | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [injection-and-ssrf-prevention](../injection-and-ssrf-prevention/SKILL.md) -> [defensive-red-team](../defensive-red-team/SKILL.md) -> [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) -> [orm-schema-validation](../orm-schema-validation/SKILL.md) -> [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) -> [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) (if personal data is present) -> [security-testing-automation](../security-testing-automation/SKILL.md) (to assess security test coverage in CI) |
| Hybrid monorepo / broad review | Apply the phase profile to all detected ecosystems and add skills for active components: queues/webhooks ([idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md), [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)), containers ([docker-compose-performance](../docker-compose-performance/SKILL.md)), frontend ([accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md), [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)), database/cache ([database-performance-optimization](../database-performance-optimization/SKILL.md), [cache-strategy-and-invalidation](../cache-strategy-and-invalidation/SKILL.md)), web ([web-end-to-end-testing](../web-end-to-end-testing/SKILL.md)), GraphQL ([graphql-api-design-and-security](../graphql-api-design-and-security/SKILL.md)), gRPC ([grpc-and-protobuf-development](../grpc-and-protobuf-development/SKILL.md)), mobile ([mobile-app-security](../mobile-app-security/SKILL.md)), serverless functions ([serverless-architecture](../serverless-architecture/SKILL.md)), multiple regions ([multi-region-architecture](../multi-region-architecture/SKILL.md)), backend services ([application-error-handling](../application-error-handling/SKILL.md), [application-profiling](../application-profiling/SKILL.md)), hosts, runtimes and base images ([host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md)), cluster workloads ([kubernetes-operations](../kubernetes-operations/SKILL.md)), edge and gateway ([api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md)), Electron/Tauri apps or browser extensions ([desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md)), native desktop apps ([native-desktop-application-development](../native-desktop-application-development/SKILL.md), [desktop-application-security](../desktop-application-security/SKILL.md)), race conditions and deadlocks ([concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)), cloud migration ([cloud-migration-planning](../cloud-migration-planning/SKILL.md)), enterprise SSO ([enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md)), compliance auditing ([security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md)), technical debt ([technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md)) or AI ([ai-system-improvement](../ai-system-improvement/SKILL.md), [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md), [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) for vector indexes and [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for labeled datasets). |

- Skip skills for components absent from the project and record why. Invoke education and media production skills directly. Once remediation is explicitly authorized, route to [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) or [orm-schema-remediation](../orm-schema-remediation/SKILL.md).
- In a partial installation, use the equivalent minimum check if a referenced sibling skill is unavailable locally. Record out-of-scope and pending items.

## 3. Consolidate and deliver results

- Run the selected skills in order and respect read-only mode. Consolidate and deduplicate findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.
- Deliver the detected stack by service, applied profile, skills run, skipped, or replaced by minimum checks, offline or environment limitations, and a prioritized remediation plan.

### Complete review or audit report

For a complete project review or audit, including a broad review across profiles, deliver the consolidated report as both `<report>.md` and `<report>.pdf`. Use Markdown as the source for the PDF so the evidence, statuses, and recommended actions agree. In read-only mode, write only the report artifacts to the designated output location. If none was specified, write them outside the audited source tree.

1. Open with the project title, date, reviewed branch or revision, and scope. Add a confidentiality note when appropriate. Follow with an executive summary, a severity count table, and the top remediation priorities.
2. Present prioritized findings in individually identified blocks. Include severity, ID, title, originating skill, technical evidence with file or source references, verification status and limitations, and recommended action. If prior findings exist, distinguish new issues from previously open ones and state which were revalidated. Include relevant changes and verified strengths when a comparison is possible.
3. Close with skills used, checks run or skipped, coverage limits, and the prioritized remediation plan. Use a compact A4 layout with numbered or clearly named sections, readable evidence, severity labels in text, and repeating table headers. Apply `references/technical-audit.css` using the recipe in `references/technical-audit.md`, or use an equivalent local renderer.
4. Open the generated PDF or inspect its rendered pages, verify readable text and intact tables and findings, then provide links to both files. If a renderer fails, retry with another available renderer and report the PDF as pending if generation is still blocked.

### Example

For a read-only pre-release review of a monorepo with Next.js, FastAPI, Prisma, RabbitMQ, and Docker Compose, select the **Pre-release** profile plus `idempotency-and-reconciliation` and `docker-compose-performance`. Audit the JS and Python lockfiles and deliver a consolidated diagnosis without modifying code.

In a partial installation, use equivalent minimum checks and record pending items.
