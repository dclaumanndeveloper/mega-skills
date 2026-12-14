---
name: incremental-legacy-modernization
description: "Use when modularizing a legacy monolith or extracting a service incrementally while preserving contracts, data ownership, and rollback (e.g. replace a legacy system gradually, no big-bang rewrite, strangler pattern, extract a service from a monolith). Use ao modernizar sistemas legados por modularização ou extração de microsserviços (p. ex.: substituir sistema legado aos poucos, sem reescrever tudo, padrão strangler, extrair serviço do monólito)."
---

# Incremental modernization and microservice extraction

## Part 1 — Reading and diagnosis

1. Define whether the goal calls for internal modularization, extraction or a sequence of the two. Record the baseline for behavior, latency, errors and consistency, and the success criteria, such as deploy independence, scale or fault isolation. Confirm the domain boundary, the owner of the new service and the capacity to operate it. Use `architecture-tradeoff-analysis` if the topology is still being decided.
2. Inventory entry points, consumers, reports, scheduled jobs, direct writes and external effects. Map the transactional invariants. Keep together whatever requires the same atomic boundary, or design a distributed flow with intermediate states and explicit compensations. Use `distributed-transactions-and-sagas` when applicable.
3. Choose a flow and delimit the migration unit, such as an organization, a partition or a set of operations. Define the write owner at each step, the compatible contracts, the limits for lag and divergence and when to pause. Plan the transfer and the return of data ownership separately from the traffic change. In read-only mode, deliver the plan without modifying code or data.

## Part 2 — Implementation and validation

Run characterization tests through the real entry point. For internal modularization, introduce a stable interface, move the responsibilities and migrate consumers flow by flow. Check dependency direction, compatibility and transactions. Use `modular-monolith-design` to detail this step. When the flow is extracted to another process, also follow the steps below.

1. Introduce an interface at the entry point and an adapter for the new service. Preserve the contracts the consumers use. Establish authentication between components, resource authorization, timeouts, operation identifiers and observability. In a parallel comparison, run only reads or suppress external effects on the candidate path.
2. Load the data and sync changes from the official source, using a consistent starting point. Preserve versions, deletions and permissions. Validate coverage and integrity with per-partition reconciliation, tracking lag and divergence. Keep the target without write authority until the handover.
3. At the authorized cutover, stop admission on the old path and drain or reconcile in-flight operations. Block old clients at the write point, including workers and reserved jobs. When authority is swapped concurrently, validate the writer's monotonic identifier in the write transaction. Confirm that the sync consumed the changes up to the source's final marker and that the invariants are preserved. Only then enable the new writer and route the migrated consumers to it.
4. Before the first write at the target, rehearse the rollback. If there are writes after the cutover, to return authority to the source, suspend new writes at the target, reconcile and replicate the accepted changes idempotently, preventing the return replication from generating new events in a loop. Confirm integrity before changing the routing. If the source cannot safely receive the state, keep authority at the target or keep the flow paused until recovery. Never forward a new attempt at an external effect without reconciling the earlier outcome.
5. Test contracts through the real entry points and simulate lag, out-of-order events, duplication, partial failure, a restarted old worker, divergence and rollback after new writes. Monitor per partition before widening. Turn off the old routes, access and replication only after verifying remaining consumers and closing the authorized rollback window.

Deliver the dependency map, the migration plan, the data ownership control, the test results and the conditions for the next step.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To extract the billing module from a monolith, define the contract and data ownership, run the new service in parallel, migrate traffic in stages and keep the rollback path.

## Related skills

- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) to compare flows.
- [progressive-delivery](../progressive-delivery/SKILL.md) to widen exposure gradually.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) to prioritize what to pay down before modernizing.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
