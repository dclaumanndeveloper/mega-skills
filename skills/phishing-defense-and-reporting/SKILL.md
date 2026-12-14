---
name: phishing-defense-and-reporting
description: "Use when reducing the impact of phishing and social-engineering emails: mail filtering and link protection, a report-phishing button, triage of reported messages, response to a clicked link or entered credentials, and awareness exercises (e.g. employees keep clicking suspicious links, what to do when someone entered a password, set up a phishing report channel). Use para reduzir o impacto de e-mails de phishing e engenharia social: filtragem de e-mail e proteção de links, botão de denúncia, triagem das mensagens reportadas, resposta a clique em link ou credencial digitada e exercícios de conscientização (p. ex.: funcionários clicam em links suspeitos, o que fazer quando alguém digitou a senha, criar um canal para reportar phishing)."
---

# Phishing defense and reporting

## Part 1 — Review and diagnosis

1. Review mail filters, quarantine, domain authentication, link and attachment rules, MFA, password policy, managed browsers, and reporting channels. Identify triage owners and response times.
2. Review past reports, clicks, compromised credentials, high-risk accounts such as finance, administrators, and support, and common incidents involving credentials, malicious attachments, invoice fraud, or executive impersonation.
3. Verify SPF, DKIM, and DMARC, impersonation protection, link rewriting or analysis, attachment isolation, phishing-resistant MFA, privilege limits, and the ability to remove a message across mailboxes.
4. Deliver findings with evidence, gaps by layer, priorities, and acceptance criteria. For an audit, finish with the report.

## Part 2 — Implementation and validation

1. Strengthen technical controls. Apply DMARC with [email-domain-authentication](../email-domain-authentication/SKILL.md), protect against domain and executive impersonation, analyze links and attachments in isolation, and require phishing-resistant MFA on privileged accounts using [authentication-and-session-management](../authentication-and-session-management/SKILL.md).
2. Provide an email-client report button or dedicated address with acknowledgment. Assign a triage owner and response deadline. Classify reports as malicious, spam, or legitimate, extract indicators, locate and remove abusive messages from other mailboxes, and block malicious senders and links.
3. For users who clicked or entered credentials, revoke sessions and reset passwords as appropriate. Review account activity, new inbox rules, and added MFA factors. Escalate suspected compromise to [incident-response](../incident-response/SKILL.md). For financial fraud, contact the bank promptly and verify through a separate channel.
4. Conduct formally authorized awareness exercises with leadership informed. Use benign examples representative of messages the organization receives, avoid humiliating participants, never collect real passwords, and offer brief training after a click. Track reporting, clicks, and time to removal.
5. Test the filters, link rewriting, report button, bulk removal, and session revocation end to end with harmless authorized messages. Verify original headers reach triage.
6. Deliver configuration, reporting and triage workflow, response playbook, exercise plan, reporting and removal metrics, account compromise metrics, and verified limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For suspicious invoice links, enforce DMARC and link analysis, add a report button that routes to triage, remove malicious messages from affected mailboxes, revoke at-risk sessions, and track whether reporting improves during exercises.

## Related skills

- [email-domain-authentication](../email-domain-authentication/SKILL.md) for SPF, DKIM, and DMARC.
- [authentication-and-session-management](../authentication-and-session-management/SKILL.md) for MFA and session revocation.
- [incident-response](../incident-response/SKILL.md) for confirmed compromise.
- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) to limit credential compromise impact.
- [threat-hunting-and-attack-coverage](../threat-hunting-and-attack-coverage/SKILL.md) to look for activity after phishing.

In a partial installation, apply equivalent minimum checks and record pending items.
