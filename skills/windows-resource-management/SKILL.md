---
name: windows-resource-management
description: Use when diagnosing Windows resource usage, reporting CPU, memory, disk, or network bottlenecks, or applying measured performance adjustments to Windows and WSL. Use também para diagnosticar consumo de recursos no Windows e WSL e aplicar ajustes reversíveis de desempenho.
---

# Windows resource management

Measure resource usage, find the bottleneck, and make reversible changes that suit the workload. Deliver a report with before-and-after measurements and observed impact.

**Execution mode.** For reviews and audits, stay in read-only mode and deliver an assessment and prioritized plan. Change files, CI, deployments, or the environment only when implementation is explicitly authorized.

## 1. Measure and diagnose

- Confirm the symptom, workload, Windows version, hardware, and whether the computer is managed. Use Task Manager for triage and Resource Monitor or Performance Monitor to correlate processes with resource use over time. In PowerShell, discover installed counter names, which can vary by language.
- Record duration, sampling interval, workload, background events, and time. Compare idle and representative usage and repeat variable workloads where possible.

| Resource | Evidence to collect |
| --- | --- |
| CPU | Total and per-process usage, spike duration, and task completion time |
| Memory | Available and committed memory, per-process usage, and paging |
| Disk | Free space, latency, activity, queue, and per-process I/O. Correlate with paging, sync, and background workloads. |
| Network | Throughput by process or interface, latency, and errors where available |
| Startup | Enabled apps, measured impact, and service or scheduled-task dependencies |

- For `vmmemWSL`, run `wsl --list --verbose` to identify active distributions. Inspect processes and containers inside Linux and compare available memory, cache, swap, and disk activity with Windows measurements. Use tools such as `free -h`, `vmstat`, and `ps`. Record evidence supporting attribution.

## 2. Apply adjustments

- Prioritize the process or configuration implicated by evidence. Tune workload, concurrency, or scheduling in the application when possible. Check purpose and measured impact before disabling optional startup items. Preserve essential services, security controls, and managed policies.
- For WSL 2, assess memory or processor limits in `%UserProfile%\.wslconfig` against host capacity and Linux workload needs. Preserve other settings, record previous values, and account for the effect on all of the user's WSL 2 distributions. Monitor swap, latency, and OOM failures. See [windows-wsl-setup](../windows-wsl-setup/SKILL.md) for installation diagnosis.
- Apply authorized changes one at a time or as a group when required. Record original values and rollback steps. Save ongoing work and confirm permission before stopping services, shutting down WSL, or restarting. On managed machines, route changes requiring unavailable elevation or policy authority to the administrator.

## 3. Verify and report

Repeat the workload under comparable conditions. Check the target metric, user-observed completion time, and effects on other resources. Roll back if performance worsens and reversal is safe. Report confirmed causes or open hypotheses, before-and-after values, changes, rollback, and pending work using `Severity | Source | Evidence | Applicability/Status | Recommended action`. In a partial installation, apply equivalent minimum checks for unavailable related skills and record pending or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If disk activity and `vmmemWSL` spike together, determine whether the disk activity comes from host paging, Linux swap, or process I/O. If build concurrency is the measured cause, tune the build first. Measure completion time, disk latency, and memory pressure again before considering a global WSL limit.

In a partial installation, apply the equivalent minimum checks and record any pending work.
