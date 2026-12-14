---
name: cross-platform-performance
description: "Use when diagnosing or improving machine performance across operating systems, measuring resource bottlenecks, or evaluating hardware upgrades (e.g. slow computer, find the bottleneck in CPU, RAM or disk, is a hardware upgrade worth it, slow VM builds). Use também para diagnosticar desempenho de máquina em diferentes sistemas, medir gargalos e avaliar upgrades (p. ex.: computador lento, achar o gargalo de CPU, memória ou disco, vale trocar o hardware, builds lentos em VM)."
---

# Cross-platform machine performance

Automatically identify the OS, measure a real workload, apply reversible adjustments, and recommend compatible upgrades when supported by evidence.

**Execution mode.** In reviews and audits, work in read-only mode and deliver a diagnosis and prioritized plan. Modify files, CI, deployments, or environments only when authorized.

## 1. Identify the environment

- Detect OS, version, architecture, CPU, memory, storage, and GPU where relevant. Determine whether the session is on the host, in a VM, container, or WSL. Record visible limits and unavailable physical resources.
- Reuse available OS-appropriate tools. If a system or metric is unfamiliar, consult platform documentation and collect only verifiable measurements.

| Platform | Example tools |
| --- | --- |
| Windows | Task Manager, Resource Monitor, Performance Monitor, and PowerShell. See [windows-resource-management](../windows-resource-management/SKILL.md). |
| macOS | Activity Monitor, `system_profiler`, `vm_stat`, and `iostat`. Verify tools and sensors supported on the model. |
| Linux | `lscpu`, `free`, `vmstat`, `iostat`, `ip`, and available sensors. |
| Other systems | OS or vendor inventory and telemetry tools. |

## 2. Measure and explain the bottleneck

- Identify the slow task and relevant metric, such as elapsed time, latency, or throughput. Record load, data, concurrency, cache state, and power conditions. Separate cold and warm runs as appropriate. Repeat where possible and report variation.
- Correlate the target metric with per-core CPU, frequency, contention, memory pressure and paging, disk latency and queues, networking, and temperatures from reliable sensors. Include GPU when relevant. In virtual environments check quotas and hypervisor CPU steal time where available. Record missing metrics.
- Use controlled comparisons to confirm hypotheses. Interpret high CPU usage, cached memory, and brief spikes in the context of the workload.

## 3. Tune and assess upgrades

- Prioritize application and workload changes such as concurrency, cache, scratch storage, or background jobs. Apply authorized reversible changes in stages. Preserve existing values, data, system policies, and security controls. Confirm authorization before service interruption or restart.
- Recommend RAM when measurable memory pressure affects the workload. Consider an SSD for storage bottlenecks, cooling for measured thermal constraints, and CPU or GPU capacity when profiling supports a benefit.
- Verify the model, manufacturer documentation, compatibility, maximum capacity, and replaceability before recommending specific parts. With VM-only access, assess virtual resources and identify host measurements needed to justify a physical upgrade.

## 4. Verify and deliver

Repeat under comparable conditions and compare performance and side effects. Record changes and rollback for each. Deliver environment details, confirmed causes or hypotheses, before-and-after measurements, prioritized upgrades, and pending work using `Severity | Source | Evidence | Applicability/Status | Recommended action`. In a partial installation, use equivalent minimum checks for unavailable related skills and record pending or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a VM build saturates CPU and temperatures are unavailable, compare cold and warm builds at the same concurrency. Check CPU quotas, memory pressure, and paging. If additional RAM has no proven benefit, prioritize the adjustment that reduced elapsed time and record that thermal data was unavailable.

## Related skills

- [home-and-office-network-optimization](../home-and-office-network-optimization/SKILL.md) for LAN and Wi-Fi diagnosis.

In a partial installation, apply the equivalent minimum checks and record any pending work.
