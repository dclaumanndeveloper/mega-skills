---
name: durable-ai-workflows
description: "Use when implementing or auditing resumable AI batch pipelines and long-running interactive agent tasks. Use ao implementar execução durável, retomada e controle de falhas em fluxos de IA."
---

# Durable AI workflows

## Part 1 — Reading and planning

1. Map stages, inputs, dependencies, intermediate results, and external effects. For batches, define the unit of progress and the partial failure policy. For interactive agents, identify the state required to resume tasks and report progress to users.
2. Define states, checkpoints, deadlines, retry limits, concurrency, and cancellation. Classify effects by whether they can be retried and reconciled. Specify how to handle uncertain external outcomes.
3. Identify which workflow, configuration, prompt, and data versions must be recorded with each run. Plan how upgrades affect in-flight runs. For audits, deliver the map, gaps, and acceptance criteria.

## Part 2 — Implementation and testing

1. Reuse existing orchestration or queue infrastructure. Persist state before marking a step complete. Associate inputs and outputs with stable run and step IDs. When the orchestrator uses replay, keep coordination deterministic and put model and service calls in the designated activities.
2. For batches, record progress per item or chunk and bound concurrency. Persist results atomically with progress updates where possible. Allow pending items to resume and identify failures requiring intervention.
3. For interactive agents, bind each run to the user identity and session. Persist relevant decisions, completed calls, and outstanding work. Keep the run active through client disconnects and recheck permission before sensitive actions after resumption.
4. Use idempotency keys for effects, guard concurrent ownership with conditional transitions, and reconcile uncertain outcomes before retrying. Retry only recoverable failures and honor the overall deadline. Apply cancellation between stages and record committed effects.
5. Test failure before and after persisting progress, including after an external write, and verify recovery without duplicates. Cover concurrency, cancellation, expiration, partial batch failures, and version changes during a run. Deliver the state model, evidence, and recovery instructions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a batch that processes thousands of documents with a model, checkpoint progress per item, make calls idempotent, and test that resuming after a failure skips completed items.

## Reference and related skills

- [Vercel — Workflow](https://useworkflow.dev/) for workflow persistence and resumption.
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for scheduling and workers.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) for steps that wait for approval.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for external effects and uncertain outcomes.

In a partial installation, apply the equivalent minimum checks and record any pending work.
