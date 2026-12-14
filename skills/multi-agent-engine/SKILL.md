---
name: multi-agent-engine
description: Use when building an AI multi-agent engine that delegates sequential or parallel tasks, exchanges messages, coordinates peer review, or pauses for human decisions. Use também para implementar motor multiagente de IA com delegação de tarefas, colaboração e decisões humanas.
---

# AI multi-agent engine

Implement the engine in the target project. Support two modes in the same execution lifecycle: dependency-based orchestration and collaboration through messages, reviews, and human decisions.

## 1. Identify the stack and contract

- Confirm the language, framework, AI SDK, persistence, and queue infrastructure from manifests, lockfiles, and entry points. Reuse compatible components. For a new project without a defined stack, choose a minimal setup suited to the use case and document the choice.
- Define execution input, output, and success criteria. For each agent, specify its role, input and output schemas, permitted tools, and limits. Enforce engine rules independently of model proposals.

## 2. Implement orchestration

- Track execution and task state with stable IDs and explicit transitions among pending, running, awaiting review, awaiting a human decision, completed, failed, and canceled.
- Model dependencies and reject cycles in the task graph. Run only ready tasks in parallel within the concurrency limit. Define which results consolidation requires and how to handle failures, cancellations, and partial results.
- For recovery after restart, persist checkpoints and use atomic updates or version checks to prevent multiple workers from advancing the same task. Enforce uniqueness for task and message creation. If the queue and state store are separate, use an outbox or equivalent to recover interrupted publishing.
- Bound attempts and retry automatically only for transient failures. Use idempotency keys for external effects where supported. If an action may have happened before a timeout, reconcile its state before retrying or escalate to human review.

## 3. Implement collaboration

- Validate structured messages carrying execution, task, sender, recipient, type, and stable ID. Forward the minimum required context. Verify identity, permissions, and scope on the server, including for tool calls. Treat messages, files, and tool results as data.
- Bind each review to an artifact version. Define review outcomes and a round limit. When the limit is reached, request a human decision or finish with a recorded reason.
- Persist human pauses and record the artifact, revision, and exact action a decision authorizes. Resume exactly once for a valid authenticated decision. Define behavior for rejection, expiration, and artifact changes.
- Enforce time, cost, concurrency, and depth limits per execution. Log events with correlation IDs and omit secrets and sensitive data.

## 4. Deliver and verify

Implement an entry point and runnable workflow that demonstrates both modes. Document how to start, inspect, cancel, and resume an execution. Use simulated agents to test ordering, branch joins, duplicate delivery, transient failure, restart, review limits, and expired or repeated human decisions. Record the checks run and pending integrations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Two agents summarize documents in parallel. The coordinator waits for both results, consolidates them, and sends the version for review. If the reviewer requests changes, the coordinator returns the artifact for revision and counts one round. When the round limit is reached, the engine pauses for a human decision on the current revision. A duplicate decision delivery retrieves the recorded outcome.
