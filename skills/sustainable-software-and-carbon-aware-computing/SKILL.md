---
name: sustainable-software-and-carbon-aware-computing
description: "Use when measuring and reducing the energy use and carbon emissions of software and infrastructure: measurement, efficient design, region and time selection, workload scheduling, and honest reporting. Use para medir e reduzir o consumo de energia e as emissões de carbono de software e infraestrutura: medição, desenho eficiente, escolha de região e horário, agendamento de cargas e relato honesto."
---

# Sustainable software and carbon-aware computing

This skill focuses on **reducing the environmental impact of running software**. See [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md) for financial costs, [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md) for sizing, [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for client performance, [application-profiling](../application-profiling/SKILL.md) for code optimization, and [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for deferrable jobs.

## Part 1 — Review and planning

1. Define the objective and scope, such as reducing emissions, meeting customer or regulatory requirements, or saving energy. Decide whether to include owned and cloud infrastructure, user devices, data transfer, and AI training and inference.
2. Collect compute, storage, and network usage by service, region, and environment, along with cloud provider emissions data. Where direct measurements are unavailable, estimate with public emissions factors and document assumptions and uncertainty.
3. Identify the largest contributors, including idle or oversized resources, always-on test environments, batch jobs, AI models, unused stored data, heavy pages and images, and redundant traffic.
4. Account for latency, data residency, availability, and cost to preserve service quality and compliance.

In **read-only mode**, deliver findings about consumption and emissions using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Remove waste first. Turn off idle resources, right-size capacity, set expiration dates for test environments, delete or relocate cold data, and remove unused features and jobs according to [unused-code-and-data-cleanup](../unused-code-and-data-cleanup/SKILL.md).
2. Improve efficiency with profiling and optimization, caching, compression, smaller queries and transfers, lighter client images and scripts, and smaller models or batching where quality permits.
3. Select lower-carbon regions when latency and residency allow. Schedule flexible batch workloads, training, and backups for cleaner energy windows with a maximum delay.
4. Prefer elastic capacity and efficient processors suited to the workload. Avoid reserving substantially more capacity than actual demand.
5. Compare before and after using the same method. Distinguish real reductions from usage fluctuations and track emissions per user or transaction to account for growth.
6. Report scope, assumptions, and uncertainty. Avoid unsupported claims such as carbon neutrality through offsets, and track emissions alongside cost in the [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md) dashboard.

## Deliverables

Deliver the scope and methodology, consumption and estimated emissions by service, prioritized actions and expected savings, region and scheduling changes, before-and-after results, and the report with assumptions and uncertainty.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a service with overnight batch processing, turn off test environments outside working hours, schedule the batch in the cleaner grid window with a six-hour maximum delay, and compare estimated emissions per transaction the following month.

## Related skills

- [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md) for tracking costs with emissions.
- [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md) for sizing to actual demand.
- [application-profiling](../application-profiling/SKILL.md) for locating the most resource-intensive code.

In a partial installation, apply equivalent minimum checks and record pending items.
