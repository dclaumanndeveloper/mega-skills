---
name: container-runtime-hardening
description: "Use when auditing or hardening Docker, Compose, or Kubernetes container runtime permissions, mounts, identities, and network access. Use para revisar e reforçar privilégios, montagens, identidades e acesso de rede de contêineres em execução."
---

# Docker and Kubernetes container hardening

## Part 1 — Reading and diagnosis

1. Identify the runtime, versions, operating system and deployment mode. Review Dockerfiles, rendered Compose and effective Kubernetes manifests, including admission mutations. Cover main processes, jobs, init containers and sidecars.
2. Record UID/GID, capabilities, privilege escalation, security profiles and access to host resources. Inventory mounts, administrative sockets, devices, shared namespaces and paths that require writing. Confirm permissions of existing volumes.
3. Map service identities and effective permissions, secret distribution and the inbound and outbound connections needed. Identify DNS, observability and external service dependencies. Verify which controls the cluster's runtime and network plugin actually enforce.

In **read-only mode**, deliver the matrix `workload | existing access | needed access | evidence` and the proposed changes. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Run workloads as an unprivileged user when compatible. Remove privileged mode, excess capabilities and host access. In Linux containers, apply supported seccomp profiles and block acquiring new privileges with the platform's corresponding control. Document exceptions per workload with an owner and a review deadline.
2. Use a read-only root where the application allows. Declare writable volumes only for the paths needed and validate ownership, permissions and persistence. Restrict secrets to the containers that need them. In Kubernetes, use a service account with minimal RBAC and disable automatic token mounting when dispensable.
3. In Docker and Compose, separate networks and publish only the ports needed. In Kubernetes, apply admission and network policies compatible with the cluster. When network policies are effectively supported, restrict ingress and egress and explicitly allow necessary flows, such as DNS. Verify the controls in execution.
4. Validate in staging with harmless resources. Check the effective user, capabilities, escalation, mounts and identity. Use a test file to confirm that writing works on the authorized volume and fails on the root configured as read-only. Test connectivity to permitted and denied test destinations, without using real credentials.
5. Exercise startup, probes, essential operations, restart and shutdown. Cover existing volumes, jobs and sidecars. In Kubernetes, validate admission and policies with disposable workloads. Rehearse the gradual rollout and the rollback before applying the configuration to authorized environments.

## Delivery

Deliver the versioned configurations, the revised matrix, the test evidence and the rollback plan. List support differences between environments and exceptions with a deadline.

See `../docker-compose-performance/SKILL.md` for performance and `../sbom-and-artifact-provenance/SKILL.md` for image origin and signing. In a partial installation, use the runtime's documentation and the project's equivalent controls.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a container that runs as root with the Docker socket mounted, run as an unprivileged user, remove the mount and the extra capabilities and confirm that the application starts and passes the tests.

## Related skills

- [untrusted-code-execution-sandboxing](../untrusted-code-execution-sandboxing/SKILL.md) to run untrusted code in a sandbox.
- [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) for the Linux host that runs the containers.
