---
name: linux-server-hardening-and-administration
description: "Use when securing or operating Linux servers and virtual machines: SSH and access, users and privileges, firewall, services, logs, updates, and baseline verification. Use para proteger e operar servidores Linux e máquinas virtuais: SSH e acesso, usuários e privilégios, firewall, serviços, logs, atualizações e verificação de uma linha de base."
---

# Linux server administration and hardening

This skill covers **Linux hosts**, including servers and virtual machines. See [container-runtime-hardening](../container-runtime-hardening/SKILL.md) and [kubernetes-operations](../kubernetes-operations/SKILL.md) for containers and Kubernetes, [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) for patching and end of support, [infrastructure-as-code](../infrastructure-as-code/SKILL.md) for declarative infrastructure, and [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md) for scripting. Work only on authorized hosts and maintain a recovery path for changes that could interrupt access.

## Part 1 — Review and diagnosis

1. Identify the distribution, version, server role, environment, provisioning method, and access holders. Inventory open ports, active services, users and groups, authorized keys, `sudo` rules, scheduled tasks, and installed packages.
2. Review SSH key authentication, password and direct `root` login settings, named accounts, key ownership and expiration, and logged administrative access through a controlled entry point.
3. Review default-deny firewall policy, minimal per-service rules, interface bindings, and protection against repeated access attempts.
4. Check sensitive file permissions, restrictive mount options, time synchronization, mandatory access controls such as SELinux or AppArmor, kernel network settings, security updates, and unused packages and services.
5. Review off-host system and authentication logs, rotation, privileged command auditing, disk, memory, and service monitoring, and backups for resources that cannot be reprovisioned.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the server untouched.

## Part 2 — Implementation and validation

1. Capture desired configuration in a configuration manager or base image so it can be reproduced and audited.
2. Stage access and network changes. Keep a session open and an alternative such as the provider console available until a new connection succeeds. Run `sshd -t` and validate firewall rules before reloading.
3. Adjust permissions and isolation per service. Use dedicated unprivileged users and service-manager restrictions such as `NoNewPrivileges` and protected directories where applicable.
4. Configure automatic security updates or a documented maintenance window. Use [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) for the patching process.
5. Verify the baseline before and after, for example with an audit tool and CIS profile. Test reboot and backup restoration.

## Deliverables

Deliver the inventory, applied baseline and rationale for accepted deviations, changes as code, before-and-after results, emergency access and rollback procedures, and pending items.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a web server with password-based SSH and all ports open, enable key authentication. Verify alternate access before disabling password and direct `root` logins. Restrict the firewall to required ports such as 22, 80, and 443, configure automatic updates, and verify improvement against the baseline.

## Related skills

- [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) for updates and end of support.
- [container-runtime-hardening](../container-runtime-hardening/SKILL.md) for containers running on the host.
- [security-audit-logging](../security-audit-logging/SKILL.md) for recording and protecting audit logs.

In a partial installation, apply equivalent minimum checks and record pending items.
