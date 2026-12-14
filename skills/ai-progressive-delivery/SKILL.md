---
name: ai-progressive-delivery
description: "Use when rolling out changes to AI models, prompts, retrieval, or agent tools across production cohorts. Use em entregas progressivas de funcionalidades de IA com comparação entre versões e reversão."
---

# Progressive delivery for AI features

## Part 1 — Reading and planning

1. Inventory the stable and candidate releases. Record effective versions of models, prompts, tools, permissions, indexes, policies, and dependencies. Check compatibility with sessions, queues, caches, schemas, and persisted data. For external actions, identify effects that can be stopped, reversed, or compensated, and the decision owner.
2. Define a concurrent baseline and representative pilot. Choose an allocation unit and keep assignment stable by session or account when state is shared. Set relevant segments, minimum volume and observation window, and quality, safety, latency, and cost limits. Specify rules and owners for expanding, holding, pausing, and rolling back. Authorization violations and data exposure can require an immediate pause regardless of averages.
3. Plan how to restore a complete compatible stable configuration. If the previous release cannot read new state, define a degraded mode or recovery release. Ensure the execution stop covers existing sessions and tasks already reserved by workers. Plan how to handle queued and active tasks and confirm external action outcomes before retrying or compensating.

## Part 2 — Implementation and validation

1. Version the effective configuration and reuse project flags or routing. Evaluate the candidate offline with reproducible scenarios. Disable external effects for mirrored traffic and use only permitted data. Track volume, errors, quality, safety, latency, and cost by version and segment. Record fallbacks and the version that responded.
2. Rehearse pause and rollback in testing with old and new sessions, caches, queues, and dependencies. Verify that stable receives new requests and that routing and authorization hold through the transition. Use idempotency keys where applicable, retain reconciliation references, and keep uncertain operations pending.
3. Once rollout is authorized, start with limited exposure. Compare the candidate and baseline under equivalent conditions, accounting for traffic mix, rare events, and delayed measurements. Confirm actual volume per segment and observability before expanding. Hold or pause according to plan if data is insufficient or telemetry degrades.
4. When a rollback threshold is reached, stop admitting new candidate requests and follow the plan for sessions, queues, and in-flight operations. Revalidate authorization at action start, including work reserved before the pause. Suspend incompatible sessions and tasks. Verify the effective version, retest the affected group, confirm candidate actions have stopped, and reconcile effects already initiated. Record decisions, evidence, and outstanding work before resuming or expanding.

Reuse `prompt-versioning-and-release`, `agent-evaluation-and-regression`, `llm-observability-and-cost-control`, and `release-readiness-review` as appropriate. Deliver the exposure plan, comparisons, rollback rehearsal results, and current deployment status.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When replacing an assistant's model, release it to a small cohort, compare quality, cost, and errors with the stable version, and define rollback criteria before expanding.
