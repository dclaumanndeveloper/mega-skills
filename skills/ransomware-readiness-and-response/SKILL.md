---
name: ransomware-readiness-and-response
description: "Use when preparing for or responding to ransomware: reducing the attack paths, immutable and isolated backups, containment steps, decisions under extortion, restoring in a clean order and verifying the environment is no longer compromised (e.g. files are encrypted, ransom note, are our backups safe from ransomware, how fast can we restore). Use para preparar-se para ransomware ou responder a um ataque: reduzir os caminhos de ataque, backups imutáveis e isolados, contenção, decisões diante da extorsão, restauração em ordem limpa e verificação de que o ambiente deixou de estar comprometido (p. ex.: arquivos criptografados, nota de resgate, nossos backups estão protegidos de ransomware, em quanto tempo restauramos)."
---

# Ransomware readiness and response

## Part 1 — Review and diagnosis

1. Identify critical systems, dependencies such as identity, DNS, networks, databases, and storage, and restore order. Record acceptable downtime and data loss per system.
2. Review exposure and propagation risks, including public remote access, shared admin credentials, phishing, missing patches, overprivileged service accounts, writable shares, hypervisor and cloud consoles without MFA, and excessive trust between network segments.
3. Check whether backup credentials are outside the primary domain, whether copies are immutable or isolated and survive administrative compromise, how long tested restoration takes, and whether retention covers delayed discovery.
4. Deliver evidence, prioritized gaps, measured or estimated recovery times, and acceptance criteria. For an audit, finish with the report.

## Part 2 — Preparation, response, and recovery

1. **Prepare.** Use phishing-resistant MFA and [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md), patch commonly exploited vulnerabilities, enforce least privilege, and use [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md). Maintain immutable or isolated backups and separate credentials following [backup-and-recovery](../backup-and-recovery/SKILL.md). Test restoration in dependency order.
2. **Write the playbook.** Document decision-makers, communication owners, legal, insurance, and authority contacts, an out-of-band communications channel, and initial containment actions. Rehearse with a tabletop exercise as in [defensive-red-team](../defensive-red-team/SKILL.md).
3. **Contain.** On detecting encryption, isolate affected systems from the network while keeping them powered on where feasible to preserve volatile evidence. Disable accounts and sessions used in the incident. Prioritize protecting backups and verify their integrity. Preserve evidence with [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) and activate [incident-response](../incident-response/SKILL.md).
4. **Investigate scope.** Determine the entry point, affected accounts and systems, potential exfiltration, and earliest likely access to select a preceding restore point. Treat exfiltration as a data incident and follow applicable notice obligations.
5. **Escalate extortion decisions.** Work with leadership, legal counsel, and specialists. Consider legal exposure, uncertain recovery, financing of criminal activity, and restoration alternatives. Refer payment decisions to leadership and contact the attacker only with formal authorization.
6. **Recover in a clean order.** Rebuild identity and credentials first, followed by infrastructure and applications, using verified images and backups predating compromise. Rotate passwords, keys, and secrets, remove the entry point, and verify restored data integrity. Increase monitoring and scan again before reconnecting.
7. **Verify and learn.** Look for remaining persistence using [threat-hunting-and-attack-coverage](../threat-hunting-and-attack-coverage/SKILL.md). Conduct a post-incident review and assign actions for discovered gaps.
8. Deliver the plan or report, measured restoration times, containment and recovery evidence, decisions and decision-makers, and open gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a file server is encrypted, isolate it without powering it down if possible, verify immutable backups, and use logs to estimate when the compromise began. Reset credentials, restore from before that date, and verify data integrity before reopening access.

## Related skills

- [backup-and-recovery](../backup-and-recovery/SKILL.md) for immutable backups and restoration testing.
- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) for recovery objectives and business continuity.
- [incident-response](../incident-response/SKILL.md) for overall incident coordination.
- [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) for evidence preservation.
- [phishing-defense-and-reporting](../phishing-defense-and-reporting/SKILL.md) for phishing as an entry vector.
- [data-incident-response](../data-incident-response/SKILL.md) for data exfiltration.

In a partial installation, apply equivalent minimum checks and record pending items.
