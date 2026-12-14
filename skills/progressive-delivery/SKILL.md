---
name: progressive-delivery
description: Use when preparing or executing authorized canary or blue-green releases on Hostinger VPS, Vercel, or a compatible deployment platform. Use também para planejar ou executar entregas progressivas canário ou blue-green e reversões seguras.
---

# Progressive deployment

Validate a new version with limited traffic or in a parallel environment before moving all traffic over. Use the routing and recovery mechanisms the project supports.

## 1. Prepare the deployment

- Identify the environment, domain, revision, artifact, stable version, routing mechanism and shared dependencies. Use [release-readiness-review](../release-readiness-review/SKILL.md) to verify the candidate.
- Confirm platform support, plan and effective configuration. On a Hostinger VPS, use the approved proxy or load balancer and consult [hostinger-auto-deploy](../hostinger-auto-deploy/SKILL.md). On Vercel, consult [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md) and confirm whether the project offers traffic splitting or only staging and promotion. If there is no verifiable splitting, use blue-green when supported or report the limitation.
- Verify compatibility between versions for migrations, events, sessions, caches and jobs. Plan schema expand and contract when needed. Make sure jobs and consumers with side effects are not duplicated by the two versions coexisting.
- Define the stages, minimum duration, minimum sample, metrics, thresholds, owners and the conditions for promotion, pause and rollback. Compare the candidate with the stable version over the same period when possible. Authorize traffic changes and automatic actions within defined limits.

## 2. Run the canary or blue-green

| Mode | Procedure |
| --- | --- |
| Canary | Validate the candidate without public traffic, send an authorized fraction to it and confirm the observed distribution. Widen in stages only after each window meets the criteria. Preserve session affinity when the application requires it. |
| Blue-green | Prepare the inactive environment with the same relevant operational configuration. Verify health, dependencies and critical flows. Switch the production route using the platform's mechanism and drain connections as needed. Keep the previous environment available during the rollback window. |

- Serialize operations on the same target. Confirm the artifact and the routing state before and after each change. If an action returns an indeterminate result, check the state before repeating it.
- Monitor latency, errors, saturation and success of the main flow per version. Include queue lag and database effects where applicable. With an insufficient sample or lost telemetry, pause the progression and record the reason.

## 3. Verify and recover

- On degradation beyond the thresholds, stop widening. If rollback is authorized and the previous version is compatible, restore the routing, confirm the revision being served and validate recovery. If incompatible data changes occurred, follow the agreed plan and consult [incident-response](../incident-response/SKILL.md) and [backup-and-recovery](../backup-and-recovery/SKILL.md).
- In an authorized environment, test an advance, a pause and a rollback, as far as the available support allows. After the switch, verify the domain, TLS, health, the version being served and the state of the deploy triggers.
- Deliver the configuration and a report with versions, stages, observed distribution, metrics per window, decisions, actions taken and pending items. If the provider or access prevents validation, identify the mechanism that went untested. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the project authorizes a 5% canary, confirm the observed fraction and wait for the combined sample. If the error rate rises above the threshold, pause and verify whether the stable version can receive all the traffic. In blue-green, test the new version through the protected endpoint before the switch and keep the previous version available until verification is complete.

## Related skills

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) to measure change failure rate and recovery.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
