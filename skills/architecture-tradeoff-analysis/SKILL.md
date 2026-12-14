---
name: architecture-tradeoff-analysis
description: "Use when a team must choose between software architecture options, resolve conflicting quality requirements, or validate an uncertain architecture decision. Use ao comparar alternativas arquiteturais e validar seus trade-offs."
---

# Architecture trade-off evaluation

## Part 1 — Reading and diagnosis

1. Define the decision, scope, owners and deadline. Record the current architecture as a baseline when there is one. Identify what motivated the change and which security, compliance, compatibility, budget or team constraints limit the options.
2. Turn requirements into scenarios with a stimulus, runtime conditions, an expected result and a measurable criterion. For example, for a traffic spike, specify the load, the measurement window and the latency and error limits. For independent delivery, specify which teams and components must publish without coordination and what delay is acceptable.
3. Separate mandatory criteria from preferences. Compare viable options considering quality, cost of change and operation, failure modes, reversibility and team capacity. Distinguish measurements, estimates and hypotheses. If you use weights, record where they come from and check whether plausible changes to a weight or an estimate alter the choice. A good aggregate score does not make up for violating a mandatory requirement.
4. Identify which uncertainties could change the decision and select the smallest representative experiment to test them. In read-only mode, deliver the matrix, the evidence gaps and the validation plan without changing code, configuration or data.

## Part 2 — Implementation and validation

1. Prepare a prototype or a reversible trial for the point of greatest uncertainty. Before running it, define the scenario, the baseline, the stopping criteria and the evidence needed. Protect the project environment's data and resources and use authorized or synthetic data.
2. Compare the baseline and the options under equivalent conditions of load, data volume, resources and dependencies. Record versions, parameters, warm-up and the number of repetitions when relevant. For latency, check the distribution and the appropriate percentiles. For availability, rehearse the relevant failure modes. For delivery, also assess operational dependencies and the effort to revert.
3. Re-evaluate the results against the criteria and document limitations, variation between rounds and hypotheses still open. When the uncertainty allows different conclusions, record the tie or the provisional decision with its deadline and the next evidence needed. Keep the experiment's conclusion separate from any authorization to deploy the option.
4. Record the decision in an ADR with context, options, evidence, consequences, owner and observable review triggers. Use `architecture-documentation-and-decisions` for the record and `load-and-capacity-testing` when the experiment involves load.

Deliver the comparison matrix, the reproducible results, the ADR and the agreed adoption or review steps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To decide between a managed queue and a self-run broker, write measurable scenarios (a peak of 5,000 messages per second, zero loss, recovery in 10 minutes), score both options against each scenario, validate the most uncertain one with a measured prototype and record the decision with the cost of reverting it.

## Related skills

- [long-running-operation-architecture](../long-running-operation-architecture/SKILL.md) Long-running asynchronous operations.
- [distributed-consistency-architecture](../distributed-consistency-architecture/SKILL.md) Distributed consistency.
- [service-mesh-architecture](../service-mesh-architecture/SKILL.md) Service mesh architecture.
- [distributed-coordination-and-leader-election](../distributed-coordination-and-leader-election/SKILL.md) Distributed coordination and leader election.
- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) to decide between building and buying.
- [stakeholder-communication-and-status-reporting](../stakeholder-communication-and-status-reporting/SKILL.md) to bring the technical decision to stakeholders.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
