---
name: kubernetes-operations
description: "Use when reviewing or operating Kubernetes workloads: manifests or Helm charts, resource requests and limits, probes, rollouts and rollbacks, disruption budgets, config and secrets delivery, and cluster troubleshooting. Use para revisar e operar cargas no Kubernetes: manifestos e Helm, requests e limits, probes, rollouts e rollbacks, PodDisruptionBudget, configuração e diagnóstico de falhas."
---

# Operating workloads on Kubernetes

This skill covers the **operation and reliability of workloads in the cluster**. Container privileges, mounts and network are in `../container-runtime-hardening/SKILL.md`, scaling is in `../autoscaling-and-capacity-management/SKILL.md`, cluster and cloud provisioning is in `../infrastructure-as-code/SKILL.md`, metrics and traces are in `../microservices-observability/SKILL.md` and reliability targets are in `../slo-and-error-budget/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Take the inventory: cluster, version, namespaces, delivery method (manifests, Helm, Kustomize or GitOps) and each workload with its type (Deployment, StatefulSet, Job, CronJob), replicas and dependencies. Confirm the context and the namespace before any command so you don't act on the wrong cluster.
2. Review the manifests: images pinned by version or digest, `requests` and `limits` consistent with measured consumption, `readinessProbe`, `livenessProbe` and `startupProbe` with criteria that don't kill healthy pods, the rollout strategy (`maxSurge`, `maxUnavailable`), `PodDisruptionBudget`, distribution across nodes and zones (anti-affinity or `topologySpreadConstraints`) and graceful termination (`preStop`, `terminationGracePeriodSeconds`).
3. Review the delivery of configuration and secrets: ConfigMaps and Secrets separate from the code, rotation without recreating everything and no sensitive value in a versioned manifest, according to `../secrets-and-credential-management/SKILL.md`. Check the storage (PVC, storage class, backup) of stateful workloads.
4. For a failure in progress, follow the path of the symptoms: pod state (`Pending`, `CrashLoopBackOff`, `ImagePullBackOff`, `OOMKilled`, `Evicted`), events, current and previous logs, probes, quotas, taints and node capacity. Separate the cause in the application, in the configuration and in the cluster.

In **read-only mode**, use only read commands (`get`, `describe`, `logs`, `events`, `diff`), without applying, deleting, restarting or editing resources, and deliver the findings in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Validate before applying: lint and render the manifests or the chart, validate the schema, `diff` against the current state and a server-side dry run. Apply first in a non-production environment.
2. Make the smallest change that addresses the confirmed cause, and one at a time: resource adjustment from measurements, fixed probes, a `PodDisruptionBudget`, distribution across zones or the rollout strategy. Keep everything versioned and, with GitOps, change the repository instead of the cluster.
3. Follow the rollout (`rollout status`) and define the success criterion and the rollback criterion before starting. On failure, revert to the previous revision and preserve events and logs for analysis.
4. Validate the behavior: node replacement or draining without unavailability, pod restarts with graceful termination, behavior under a memory limit and recovery after the failure of a replica or zone, in an authorized environment and according to `../service-resilience-testing/SKILL.md`.
5. Record the diagnosis and the change: symptom, evidence, cause, change, measured result, how to revert and residual risks.

## Delivery

Deliver the inventory, the prioritized findings, the validated changes (diff and dry run), the rollout result, the rollback plan and what remained unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For pods restarting in production: `describe` shows `OOMKilled` and the memory `limit` is below the measured usage. Adjust `requests` and `limits` in staging, validate the rollout with a rollback criterion and confirm there are no new restarts and no drop in availability.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
