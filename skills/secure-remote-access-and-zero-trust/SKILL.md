---
name: secure-remote-access-and-zero-trust
description: "Use when securing how people and devices reach internal systems remotely: VPN or zero-trust access, conditional access, device posture, privileged access, and access logging. Use para proteger como pessoas e dispositivos acessam sistemas internos remotamente: VPN ou acesso zero trust, acesso condicional, postura do dispositivo, acesso privilegiado e registro de acessos."
---

# Secure remote access and zero trust

This skill covers **how people and devices reach internal systems**. See [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md) for cloud network boundaries, [enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md) for identity and provisioning, [authentication-and-session-management](../authentication-and-session-management/SKILL.md) for application sessions, [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) for hosts, and [cloud-iam-least-privilege](../cloud-iam-least-privilege/SKILL.md) for cloud permissions.

## Part 1 — Review and diagnosis

1. Inventory staff, third parties, and service accounts, along with the applications and servers they access, managed or personal devices they use, and current paths such as VPNs, direct SSH, exposed consoles, and bastions.
2. Identify internet-accessible administrative services, network-wide VPN access, shared credentials, accounts without MFA, and grants without expiration.
3. Compare the current model with zero trust. Authenticate and authorize each access by user, device, context, and specific resource. Evaluate requests regardless of network location.
4. Assess privileged access, including separate administrator accounts, time-limited and justified elevation, session recording or logging, and emergency procedures.
5. Assess visibility. Check whether records identify user, device, source, and resource, whether abnormal behavior triggers alerts, and whether retention supports investigations.

In **read-only mode**, deliver the inventory and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the environment untouched.

## Part 2 — Implementation and validation

1. Require phishing-resistant MFA for remote access using security keys or passkeys. Disable weak recovery and second-factor methods.
2. Replace broad access with per-application access through a proxy or narrowly segmented VPN. Enforce group and resource policies and keep administrative services off the public internet.
3. Apply conditional access based on device posture, including updates, disk encryption, and active protection, and contextual risk. Provide a clear recovery path for blocked users.
4. Introduce approved, time-limited privileged access and remove permanent shared credentials. Give third parties individual accounts with explicit scope and expiration.
5. Roll out in stages to a pilot group and verify emergency access before closing old paths. Measure impact on work to discourage workarounds.
6. Test authorized and denied paths, including noncompliant devices, disabled accounts, expired third-party access, unauthorized resources, and identity provider outages.

## Deliverables

Deliver the inventory, access model, policies by group and resource, emergency procedure, allow and deny test results, logging and alerts, and exceptions with owners and review dates.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a team using a broad VPN to reach an admin console, put the console behind a proxy enforcing user and device policies. Require security keys, give administrators time-limited elevation, and verify denial for a laptop without disk encryption.

## Related skills

- [enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md) for identity and account lifecycle.
- [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md) for cloud network boundaries.
- [security-audit-logging](../security-audit-logging/SKILL.md) for access records and retention.

In a partial installation, apply equivalent minimum checks and record pending items.
