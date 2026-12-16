---
name: incident-response
description: "Use when triaging service alerts, investigating operational or security incidents, recommending or executing authorized mitigations, verifying recovery, or running the post-incident review and runbooks. Use também para triar alertas, investigar incidentes operacionais ou de segurança, mitigar, comunicar o andamento, validar recuperação, conduzir a revisão pós-incidente sem culpados e escrever runbooks de plantão."
---

# Incident response

Investigate the alert, reduce the impact within the authorized scope and confirm recovery with observable signals. Keep a timeline with time and timezone.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

To coordinate messages across audiences during a reputational crisis, use [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md).

## 1. Triage and scope the impact

- Record the origin, time, environment, service, version, dependencies and symptoms. Confirm whether the failure affects users, internal processes or the collection itself. Estimate reach, duration and severity by the project's policy. Identify the owner and the coordination channel.
- Consult metrics, logs and traces according to [microservices-observability](../microservices-observability/SKILL.md). Correlate the first signal with releases, configurations, queues, databases and external dependencies. Record evidence and hypotheses with their degree of confidence. Protect sensitive data and preserve evidence, especially in security incidents.

## 2. Recommend and carry out mitigation

- Choose the smallest reversible action that reduces the impact. State the target, the expected effect, the risks to data, the success criteria and the conditions for rolling back. Verify existing authorization and record who authorized actions that change production. When authorization is missing, continue the investigation and leave the indicated action as pending.
- Before reverting a deploy, confirm the previous artifact and its compatibility with the current database and events. Use the platform's deploy skill, [Hostinger](../hostinger-auto-deploy/SKILL.md) or [Vercel](../vercel-auto-deploy/SKILL.md).
- If you need to recover data, use [backup-and-recovery](../backup-and-recovery/SKILL.md) to confirm the environment, recovery point, impact on writes and validations before the switch. If there is a confirmed vulnerability in the code, use [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) to prepare and verify the defensive fix.
- Maintain incident communication: one owner for the updates, a defined cadence (for example, every 30 minutes while there is impact), a message with what is known, the impact, what is being done and the next update, without speculating on the cause or exposing data. Prepare the text for the status page and for customers, and publish only with explicit authorization, recording the time and the owner. Close with a resolution message.
- Carry out authorized actions in steps. Record the time, target, result and next check. If an operation returns an indeterminate result, check the state before repeating. Send external communications only with explicit authorization.

## 3. Confirm recovery

Compare errors, latency and success of the main flow with the conditions before the incident. Check dependencies, queues, data integrity and whether the alert resolved. Observe a window compatible with the traffic and the nature of the failure. If the mitigation is partial or evidence is missing, record the residual impact and keep the state under monitoring.

## 4. Deliver the report

Include a summary, impact, timeline, hypotheses, recommended and executed actions, verification and final state, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Record the confirmed cause when there is evidence, leave open questions explicit and tie actions to owners when known. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

## 5. Post-incident review and runbooks

Run this step after recovery, with those involved and the service owner. For review or audit requests, deliver only the draft and the diagnosis of the runbooks, in read-only mode.

- Rebuild the timeline from the verified facts, the hypotheses and the gaps, and measure the time to detect, respond and recover. Analyze the contributing factors (detection, alerts, runbooks, changes, dependencies, communication and decisions made with the information available at the time) in language about systems and processes, without assigning blame to people. Mark as a confirmed cause only what has evidence and record what worked and what was luck. Use [slo-and-error-budget](../slo-and-error-budget/SKILL.md) for the impact on the error budget and [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) in security incidents.
- Record the report in a fixed template: summary and impact (users, duration, data), severity, timeline, detection, cause and contributing factors, what worked, actions with an owner and deadline, and a follow-up review at 30 days to confirm the actions had an effect. Share the report with those affected and with the organization, and use the recurrence of causes to prioritize. Turn the conclusions into verifiable actions, each with an owner, deadline, completion criterion and the risk it reduces. Prefer actions that remove the class of failure, such as automation, limits and tests. Record them in the project's tracker, follow them to completion and confirm the effect with evidence, such as a test that reproduces the failure or an alert that fires in the scenario.
- Write or fix runbooks for the scenarios exposed: symptoms and associated alerts, initial checks, safe and reversible actions in order, escalation criteria and how to confirm recovery, identifying the steps that require authorization. Ask someone who did not write them to run them in an isolated environment, fix whatever confused or failed and link each actionable alert to its runbook ([incident-monitoring-setup](../incident-monitoring-setup/SKILL.md)).

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If errors rise after a deploy, compare the versions and validate whether a migration made the previous one incompatible. If rollback is compatible and authorized, perform it and confirm the main flow, the error rate and the queue processing. If the cause is still under investigation, record the service's recovery and the hypothesis separately. After recovery, record why the alert fired late, create the action to adjust the threshold and a load test, and write a runbook to drain the queue safely.

## Related skills

- [data-incident-response](../data-incident-response/SKILL.md) to handle incidents involving published data.
- [stakeholder-communication-and-status-reporting](../stakeholder-communication-and-status-reporting/SKILL.md) for communication with stakeholders outside incidents.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) for on-call, escalation and operational readiness.
- [ransomware-readiness-and-response](../ransomware-readiness-and-response/SKILL.md) for ransomware incidents.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
