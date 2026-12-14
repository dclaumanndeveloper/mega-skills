---
name: database-replication-and-failover
description: "Use when designing or validating primary-replica database replication, read routing, planned switchovers, or failover. Use para configurar replicação de bancos, rotear leituras e ensaiar a troca segura de primário."
---

# Database replication and failover

## Part 1 — Review and diagnosis

1. Identify the engine, version, management model, primary, replicas, and failure domains. Check who decides promotion, how quorum works, and who can write through each endpoint, including via direct connections and existing sessions.
2. Agree on RTO and RPO with owners. Document where the engine acknowledges a write and where it can be read back. Compare synchronous and asynchronous replication by latency, acceptable loss, and availability when a replica fails. Verify the guarantees of the actual configuration.
3. Measure log transmission, persistence, and replay lag using engine metrics. Classify reads by whether they tolerate lag or must see a recently acknowledged write. Set lag thresholds, capacity for rerouted reads, and alerts for quorum loss or replication failure.
4. Define separate criteria for planned switchover and failover. Determine how to prove the old primary can no longer write and how to compare log positions in the same lineage. Record possible loss as unknown when it cannot be determined.

In **read-only mode**, deliver the topology, observed metrics, risks, and drill plan. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Configure replication, routing, and alerts in isolation with engine or provider features. Route consistency-sensitive reads to the primary or use a verified equivalent guarantee. Remove lagging replicas from routing according to application policy.
2. For a planned switchover, drain writes and wait for the replica to reach the cutover point. After a failure, select a healthy candidate and check how much acknowledged log data it retains. Suspend promotion if quorum is missing, fencing is uncertain, or estimated loss exceeds the accepted limit. Escalate excessive or unknown loss to the decision owner.
3. Before promoting a single replica, verify that writes to the old primary are fenced using a supported mechanism. Test existing sessions and direct access. After promotion, update routing, recycle connections, and validate recovery of reads and writes through the application.
4. Reconcile ambiguous transaction outcomes with durable identifiers or business records before retrying. Keep the former primary isolated until divergence is checked and the server is rebuilt or rejoined as a replica using a supported procedure. Treat a return to the original node as another planned switchover.
5. Drill a network partition with an active former primary, replica lag, and a timeout after the server acknowledges a write. Use identifiable writes to measure loss and duplication, confirm a single writable primary, and measure RTO from failure to application-verified recovery.

## Deliverables and limits

Deliver the diagram, configuration, read policy, alerts, promotion and rejoin procedure, measurements, and stop criteria. Limit production promotions and drills to authorized scope.

See `../backup-and-recovery/SKILL.md` for restoration and `../service-resilience-testing/SKILL.md` for failures spanning services. In a partial installation, use equivalent engine and project procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When routing reads to a replica, accommodate lag by reading from the primary immediately after a write. Rehearse a planned switchover in a test environment and measure recovery time and data loss.
