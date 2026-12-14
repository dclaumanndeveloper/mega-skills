---
name: secrets-and-credential-management
description: "Use when auditing secret storage and access, configuring a secret manager, or planning and executing authorized credential and certificate rotation (e.g. leaked API key, store passwords and tokens safely, vault, rotate credentials and certificates). Use também para auditar segredos e permissões, configurar cofre de segredos e rotacionar credenciais ou certificados (p. ex.: chave de API vazada, guardar senhas e tokens com segurança, cofre de segredos, rotacionar credenciais). Use para auditar permissões de acesso a chaves, certificados e credenciais."
---

# Secrets and credential management

Audit the use of secrets and implement authorized changes in the chosen environment. Record metadata and sanitized evidence throughout the work.

**Execution mode:** for review or audit requests, stay in read-only mode (no editing files, changing CI, deploying or making changes to the environment) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Inventory and audit

- Confirm the project, environments, owners, secrets manager and the identities of the application or CI. Identify references to tokens, passwords, keys and certificates in code, deploy, infrastructure and dependent services.
- Record type, sanitized identifier, origin, consumers, scope, expiry and rotation policy. Use read and metadata operations where possible. Avoid retrieving values when they are unnecessary. Keep values out of logs, reports, tickets, artifacts and command-line parameters.
- Use defensive checks that mask values to detect possible exposures. Review excessive permissions, shared credentials, expired secrets and differences between environments. Record sanitized evidence, impact, priority and owner.
- On confirmed or suspected exposure, preserve evidence and use [incident-response](../incident-response/SKILL.md). Coordinate immediate revocation or containment according to risk and authorization. Treat removing values from Git as its own piece of work, since copies and history can persist.

## 2. Configure storage and access

- Reuse the service the project has approved, such as the CI's protected storage, Vault or the cloud provider's manager. Separate environments and grant each consumer the minimum access. Prefer workload identity and temporary credentials where supported.
- Version references and policies. Inject values through the environment's protected mechanism. Preserve availability when migrating consumers and test access failures in a suitable environment. Also protect the state and plans of infrastructure tools.
- For certificates, check the chain, names, validity, renewal and termination points. Protect the private key and confirm the certificate presented by the endpoints that must receive it.

## 3. Perform an authorized rotation

1. Confirm the credential, environment, consumers, window, recovery strategy and authorization. Check whether the provider allows simultaneous versions. Without overlap, plan a coordinated switch and confirm the expected interruption.
2. In a planned rotation with overlap, create the new version in the protected store, update the consumers in stages and test authentication and representative operations. Include scheduled jobs, replicas and failover paths where applicable.
3. Verify the migration of the consumers before revoking the previous version. If validation fails, stop the switch and use the planned recovery mechanism. In case of compromise, use a safe credential according to the incident response.
4. After revocation, check the operation of the consumers and the state of the credential at the provider. Record the next renewal or configure expiry alerts when requested.

## 4. Deliver

Include the scope, the sanitized inventory, the prioritized findings in the minimum schema `Severity | Origin | Evidence | Applicability/State | Recommended action`, the changes made, the checks per consumer and the pending items. State whether the previous credential is still active and why, where applicable. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimum check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To migrate a token used in deploy and in a nightly job, register the new version in the protected store. Update and validate both consumers, including a representative run of the job, before revoking the previous token in a planned rotation.

In a partial installation, apply the equivalent minimum checks and record what is pending.
