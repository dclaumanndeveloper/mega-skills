---
name: host-and-runtime-patch-management
description: "Use when planning or executing operating system, runtime, and base image patching, including inventory, end-of-life tracking, maintenance windows, and rollback. Use para planejar e executar a atualização de sistema operacional, runtimes e imagens base: inventário, fim de suporte, janelas de manutenção e reversão."
---

# Host and runtime patch management

This skill covers the **operating system, runtime and base image** layer. Code dependencies live in `../dependency-update-automation/SKILL.md` and fixes for review findings in `../cybersecurity-remediation/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Build the inventory: hosts, VMs, container nodes, base images, runtimes (Node, Python, Java, .NET, Go), databases and installed agents, with current version, owner, environment and criticality. Identify assets with no owner, unmanaged or outside the inventory.
2. Classify each item by support status: maintained version, end of support approaching or already over. Record the vendor's end-of-support date and what blocks the update, such as a version dependency or legacy software.
3. Prioritize updates by exposure and risk: internet-facing services, vulnerabilities with known or highly likely exploitation, assets with sensitive data and unsupported components. Check the lag against the deadline set by the project's policy and record exceptions with reason, owner and deadline.

In **read-only mode**, deliver the inventory, the matrix `asset | version | support | exposure | priority | blocker` and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Define the policy: deadlines per priority, maintenance windows, pre-test environments and approval criteria. Prefer rebuilding images and replacing instances over modifying running hosts, and version the configuration per `../infrastructure-as-code/SKILL.md`.
2. Update in stages: staging, a small subset of production, then the rest, with a health check between stages and an automatic pause on deviation. For services with replicas, update one at a time and preserve capacity. Plan restarts and dependency order, such as database before application when required.
3. Before updating, confirm a backup or recovery point per `../backup-and-recovery/SKILL.md` and define the rollback: previous image kept, pinned package and return criterion. For a major version update of a runtime or database, run the compatibility tests and use `../zero-downtime-schema-migrations/SKILL.md` if there is a schema change.
4. Automate detection of outdated and end-of-support versions, with an alert to the owner. For containers, rebuild base images on a schedule and when a relevant fix appears, and validate the result with `../container-runtime-hardening/SKILL.md`.
5. Validate in an isolated environment before production: startup, health, critical flows, performance and error logs. Confirm that the effective version changed on all targets, that no old nodes remain and that rollback works in a test.

## Delivery

Deliver the inventory, the policy, the staged plan with windows, the validation evidence and the rollback plan. Flag assets without an owner, expired exceptions and items not yet updated. Applying changes in production requires authorization and an approved window.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a runtime base image whose support ends in two months, rebuild the image on the maintained version, run the tests in staging, deploy to one replica in production, confirm health and only then update the others, keeping the previous image for rollback.

## Related skills

- [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) for secure host configuration beyond updates.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
