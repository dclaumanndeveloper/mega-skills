---
name: control-plane-reconciliation
description: "Use when a control plane must provision and manage resources asynchronously from declared desired state (e.g. reconciliation loop, controller or operator, desired state and actual state, converge to declared configuration). Use ao projetar provisionamento declarativo e reconciliação do ciclo de vida de recursos (p. ex.: laço de reconciliação, controlador ou operador, estado desejado e estado real, convergir para a configuração declarada)."
---

# Control plane architecture for provisioning

## Part 1 — Review and diagnosis

1. Identify managed resources, owners, and allowed create, update, and delete operations. Map who declares desired state, where observed state comes from, and which parts of the service must keep running if the control plane goes down.
2. Define stable identity, desired-state generation, and observed state for each resource. Distinguish acceptance of a request from resource availability. Specify how to report observed generation, readiness, transient failures, and blockers requiring intervention. Document the attributes owned by the reconciler and those that external actors can change.
3. Map dependencies, concurrent operations, and irreversible effects. Define operation order, how to confirm the current generation, and treatment of partially created resources. For deletion, define authorization, ownership, dependents, and retention. In read-only mode, deliver the map, contracts, and test scenarios.

## Part 2 — Implementation and validation

1. Persist desired state before initiating effects. Allow progress queries by resource and generation. Have each cycle read current state, observe the provider, and apply only differences it owns. If using notifications, keep periodic reconciliation to catch drift or missed events.
2. Control concurrency per resource identity. Check the current generation and permissions before producing effects. Use conditional operations or version checks at the destination where supported. Finalize status conditionally so a stale worker cannot mark a new generation ready. If an older effect is already in flight, confirm its outcome and reconcile it with the current generation before starting a conflicting operation.
3. Use stable references to locate external effects. After a timeout, verify the outcome with the provider before retrying. Keep unknown outcomes pending and use `idempotency-and-reconciliation` for retries. On deletion, verify identity and ownership and retain the deletion record until dependents are handled and the result is verified. Use `infrastructure-as-code` when the provisioning workflow is already managed that way.
4. Test with disposable resources. Simulate successful creation with a lost response, a new generation during execution, external changes, a missing dependency, two reconcilers, interrupted deletion, and restart. Verify that the current generation converges without duplicates and that blockers remain visible. Stop the control plane in a test and verify existing resource behavior and reconciler recovery.

Deliver the desired and observed state contract, reconciliation flow, concurrency and deletion rules, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a service that creates database instances on demand, persist desired state, have a controller reconcile actual state idempotently, and test recovery after failure during creation.
