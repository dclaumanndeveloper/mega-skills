---
name: cloud-network-segmentation
description: "Use when auditing or enforcing network boundaries across cloud subnets, environments, accounts, or projects. Use para revisar e aplicar segmentação de rede entre sub-redes, ambientes, contas ou projetos na nuvem."
---

# Cloud network segmentation

## Part 1 — Reading and diagnosis

1. Inventory networks, subnets, effective routes, firewall rules, load balancers and public and private endpoints. Include IPv4 and IPv6 where applicable, private DNS, NAT, peering, VPN and transit networks. Record owners and associate the controls with each path.
2. Build with the owners the matrix `source | destination | port and protocol | purpose | expected decision`. Include ingress, egress and traffic between tiers and environments. Cover administration, DNS, monitoring, managed services and recovery. Record the service identity when the policy depends on it.
3. Compare the matrix with the effective reach observed in configurations, native analyzers and authorized flow logs. Consider priorities, inherited rules, return paths and stateful and stateless controls. Identify public alternatives and differences between the normal path and the failover path. Record the limitations of the tools and evidence.

In **read-only mode**, deliver the topology, the matrix and the proposed changes. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Model the changes in the project's infrastructure as code. Separate environments and tiers per the matrix. Limit rules to the sources, destinations and ports needed, prefer private endpoints when compatible and preserve authentication and authorization controls in the services.
2. Prepare the new approved rules and routes before removing old permissions. Review the plan to detect temporary exposure, loss of the administrative path or a change in the return path. Validate authorized recovery access outside the path that will be modified.
3. In staging, run harmless, targeted connections between the test sources and destinations defined in the matrix. Prove permitted flows with application responses and denied flows with policy evidence or logs when available. Distinguish a network block from a DNS failure, an unavailable service or an authentication refusal.
4. Verify private DNS, return routes, IPv6 when enabled and indirect dependencies. Repeat the critical cases with replaced resources, after scaling and at the failover destination. Compare the expected results with the effective configuration.
5. Apply in authorized stages and monitor connection errors and unexpected denials after each change. Define the threshold to stop and restore only the routes and rules needed to recover the service. Repeat the matrix validation after the rollback.

## Delivery and limits

Deliver the diagram, the revised matrix, the versioned changes, the flow evidence and the rollback procedure. Record exceptions with an owner and a review deadline, plus the paths not yet verified.

See `../infrastructure-as-code/SKILL.md` for versioning and deployment and `../container-runtime-hardening/SKILL.md` for controls in the container runtime.

## Related skills

- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) for remote access by people and devices.

In a partial installation, use the platform's equivalent controls and analyzers.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a staging environment reaches the production database, restrict the routes and security groups between the networks, test that the connection is denied and that legitimate flows keep working.
