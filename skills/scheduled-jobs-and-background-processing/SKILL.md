---
name: scheduled-jobs-and-background-processing
description: "Use when designing or implementing recurring schedules and asynchronous work with queues and workers. Use ao planejar, implementar ou revisar tarefas agendadas e processamento em segundo plano."
---

# Scheduled jobs and background processing

To distribute CPU-intensive computations across local workers, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Part 1 — Reading and planning

1. Review triggers, schedulers, queues, workers, and dependencies. For each job, document its trigger, scope, expected effects, duration, volume, and deadline.
2. For recurring jobs, define the time zone, behavior during clock changes, handling of missed windows, and overlap policy. For asynchronous jobs, define concurrency limits, expiration, retries, ordering where required, and cancellation conditions.
3. Identify effects that can occur twice or fail partway. Define the logical run identity, progress tracking, handling of uncertain outcomes, metrics, alerts, and acceptance criteria.
4. Deliver the inventory, gaps, and rollout plan. For review requests, stop after the report.

## Part 2 — Implementation and testing

1. Reuse the stack's scheduler and queue when they meet the requirements. Generate a stable identity for each scheduled occurrence and handle missed runs according to policy. Across replicas, use durable records or a uniqueness constraint to prevent duplicate triggers.
2. For asynchronous jobs, persist the request and guarantee publication when it depends on a business change. Pass identifiers and only the necessary data to the worker. Acknowledge after persisting the result or a recoverable checkpoint.
3. Make effects idempotent and enforce duration and concurrency limits. Renew task leases as needed and prevent workers from completing tasks after losing ownership. For external effects with uncertain outcomes, reconcile state before retrying.
4. Distinguish transient and permanent failures. Use bounded retries with backoff and jitter. Record the final cause and keep enough context for authorized reprocessing. Preserve recoverable progress during worker shutdown.
5. Test clock changes where applicable, missed windows, overlap, duplicate triggers, growing queues, timeouts, worker failure after an effect, and recovery without duplicate effects. Verify schedule pausing and controlled reprocessing.
6. Deliver changes, test evidence, and operating instructions. Monitor trigger lag, message age, duration, permanent failures, and overdue jobs.

## Monitoring missed starts and completions

1. Derive expected occurrences from the versioned schedule and its time zone in a monitor that runs independently of the scheduler and worker. Use stable occurrence IDs and explicit start and completion deadlines. Account for daylight-saving rules, authorized pauses, and maintenance windows.
2. Reconcile expected occurrences with durable start and terminal records. Distinguish a missed start, an overdue running job, a terminal failure, and unavailable evidence. Group retries under the original occurrence and keep late completion visible without erasing the missed deadline.
3. Monitor the checker itself through a separate heartbeat and alert route. In staging, stop the scheduler before a known occurrence and verify a missed-start alert without job logs. Also test a hung worker, a terminal failure, an authorized pause, and recovery. Record routing, deadlines, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a job that sends a report every morning, define the time zone and missed-run behavior, prevent duplicate execution across replicas, and test worker failure during processing.

## Related skills

- [transactional-outbox](../transactional-outbox/SKILL.md) for publication tied to business changes.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for reprocessing and uncertain outcomes.
- [durable-ai-workflows](../durable-ai-workflows/SKILL.md) for durable AI workflows.
- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) for cross-system workflows using low-code tools.
- [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) for time zones, daylight saving time, and recurrence.

In a partial installation, apply the equivalent minimum checks and record any pending work.
