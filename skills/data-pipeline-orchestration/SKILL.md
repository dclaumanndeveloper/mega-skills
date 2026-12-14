---
name: data-pipeline-orchestration
description: "Use when an analytics pipeline must run and publish based on the readiness of versioned dataset partitions (e.g. orchestrate ETL jobs, DAGs with dependencies and retries, Airflow-style scheduling, rerun without duplicates). Use ao orquestrar pipelines por dependências de dados e critérios de prontidão (p. ex.: orquestrar jobs de ETL, DAGs com dependências e novas tentativas, agendamento estilo Airflow, reexecutar sem duplicar). Use para agendar cargas de dados recorrentes e monitorar fluxos de ETL."
---

# Pipeline orchestration by data availability

## Part 1 — Reading and diagnosis

1. Map the graph of inputs, transformations and outputs. Identify owners, partition granularity, calendar and timezone. Define how to relate partitions across sources with different granularities and which inputs are mandatory or optional.
2. Define readiness with evidence of a complete and valid publication, such as a confirmed manifest, a watermark or a published version with checks passed. Distinguish a valid empty partition from a missing, late and incomplete one. Document the wait deadline, the exception policy and the handling of corrections.
3. Define the execution and publication states per partition. Plan how to reproduce the result with pinned versions of the inputs and the transformation. In read-only mode, deliver the graph, the readiness criteria and the test plan.

## Part 2 — Implementation and validation

1. Reuse the project's orchestrator and declare the dependencies of each partition. Treat notifications as signals to check readiness at the official source. Before running, validate the mandatory inputs and pin their versions in an execution manifest. If an input changes, preserve the manifest on a retry or open a new revision according to the policy.
2. Use a stable identity per pipeline, partition and revision. Eliminate duplicate triggers and coordinate runs that compete for the same output. Rerun only pending or invalidated steps and reuse results only when inputs and transformation remain compatible.
3. Write intermediate outputs without exposing them as complete. Validate the output and publish it with an atomic or versioned transition. Prevent an old run from overwriting a newer revision. Record the actual origin of the inputs and distinguish waiting, lateness, failure and completed publication.
4. Test the pipeline with two sources for the same period, one of them late, duplicate notifications, an error after a partial write, an input corrected during a retry and a selective rerun. Verify that consumers read only outputs authorized for the slice. Use `data-contract-design-and-validation` for the inputs' guarantees and `historical-data-backfill` for authorized historical recomputation.

Deliver the graph, the readiness policy, the execution manifest, the publication contract and the test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a report that depends on two loads, run the transformation only when both of the day's partitions are ready and validated, and test the delay of one of them and the rerun of a day.
