---
name: incident-monitoring-setup
description: "Use when implementing incident monitoring and actionable alerts in a project or integrating and testing its existing alerting and notification stack (e.g. alerting rules, get notified when production is down, noisy alerts, Slack or paging notifications). Use também para configurar monitoramento de incidentes, regras de alerta e roteamento de notificações (p. ex.: regras de alerta, ser avisado quando produção cair, alertas barulhentos, notificações no Slack ou plantão). Use para criar monitoramento de fila atrasada e avisar quando um serviço cai."
---

# Incident monitoring in the project

Implement rules, routing and response instructions in the repository. Use the existing stack when compatible. For a project without observability, use [microservices-observability](../microservices-observability/SKILL.md) as a reference for instrumenting and collecting signals.

## 1. Map signals and destinations

- Detect the stack, environments, critical services, indicators, dashboards, rules and existing integrations. Identify who responds for each service. Reuse existing alerts and routes to avoid duplicate notifications.
- Tie each rule to an observable impact, such as unavailability, a persistent rise in errors, latency, a lagging queue or failure of a critical flow. Use metrics, logs or synthetic checks according to the signal. Define a minimum duration and a minimum event volume when the metric is sensitive to small samples.
- Use the service's objectives or reference measurements to define thresholds and windows. Record provisional values when history is missing. Treat collector failure and the absence of data as explicit conditions, considering signals that are legitimately inactive.

## 2. Implement rules and routing

- Version rules, templates and routing configuration using the mechanism the project has adopted. Label each alert with service, environment, severity, indicator, window and owner. Include in the notice the observed condition and links to the dashboard and the response procedure when available.
- Separate environments, group correlated signals, and configure deduplication and recovery. Use escalation and maintenance windows according to the project's policy. Preserve independent signals that require their own action.
- Configure Slack, Discord, email or the existing channel according to the authorized destination. Keep tokens and webhook URLs in the secrets manager. Validate references without exposing values. Minimize personal data and sensitive details in the message body.
- Link the triage procedure to the [incident-response](../incident-response/SKILL.md) skill. Alert delivery tells what to investigate and who to call.

## 3. Verify and deliver

- Validate the syntax and test rules with synthetic series or events. Cover normal operation, sustained failure, a transient spike, missing data and recovery. Confirm that a problem generates the expected set of alerts.
- In a test environment, verify the flow of collection, evaluation, triggering, delivery and resolution on the authorized channel. Separate failures in the rule, in the monitor and in the sending integration. Use external test notifications only for authorized destinations.
- Deliver the versioned changes and a report with coverage, criteria, owners, destinations and results. State which environments had the flow verified and which depend on credentials, infrastructure or a pending deployment. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the API responds normally while the age of the oldest message keeps growing, alert on processing lag. Use the threshold and window defined for the queue, group by service and environment and test triggering and resolution at an authorized destination.

## Related skills

- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) for alerts with adaptive thresholds.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) for alert quality and the on-call rotation.

In a partial installation, apply the equivalent minimal checks and record what remained pending.

See [status-page-and-incident-communications](../status-page-and-incident-communications/SKILL.md).
