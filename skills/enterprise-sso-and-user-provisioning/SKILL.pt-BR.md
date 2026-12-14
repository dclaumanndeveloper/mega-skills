---
name: enterprise-sso-and-user-provisioning
description: "Use when adding or reviewing enterprise SSO (SAML, OIDC) and automated user provisioning and deprovisioning (SCIM, just-in-time) for B2B customers. Use para adicionar ou revisar SSO corporativo (SAML, OIDC) e provisionamento e desligamento automáticos de usuários (SCIM, just-in-time) em clientes B2B."
---

# SSO corporativo e provisionamento de usuários

Esta skill trata da **federação de identidade de clientes corporativos**. Login, MFA e sessões do próprio produto ficam em `../authentication-and-session-management/SKILL.md`, isolamento entre clientes em `../authorization-and-tenant-isolation/SKILL.md`, consentimentos de aplicativos em `../oauth-app-consent-governance/SKILL.md` e planos e limites em `../subscription-entitlements-and-quotas/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Levante o contexto: provedores de identidade suportados (Entra ID, Okta, Google Workspace e outros), protocolos (SAML 2.0, OIDC), quem configura (autoatendimento ou suporte), modelo de tenant e como o domínio do e-mail define o cliente.
2. Revise a validação do SAML ou do OIDC: assinatura da asserção ou do token, emissor, audiência, expiração, `InResponseTo` ou `nonce`, tolerância de relógio, proteção contra reuso e contra XML signature wrapping, e uso de bibliotecas mantidas. Nunca aceite asserção sem validar a assinatura com o certificado do cliente.
3. Revise o vínculo da identidade: chave estável (por exemplo, o identificador do provedor, não só o e-mail), o que acontece com e-mails repetidos ou alterados, contas existentes, criação automática (JIT) e atribuição de papéis a partir de grupos ou atributos, sem permitir autoelevação.
4. Revise o ciclo de vida: provisionamento e atualização por SCIM, desativação imediata de quem sai da empresa, revogação de sessões e tokens, acesso de emergência (`break-glass`) e o que ocorre se o provedor do cliente ficar indisponível ou o certificado expirar.
5. Revise a imposição: SSO obrigatório por domínio, bloqueio de login local para usuários federados, e isolamento para que um cliente não consiga se autenticar em outro tenant.

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, e o plano, sem alterar configurações de clientes.

## Parte 2 — Implementação e validação

1. Reutilize bibliotecas ou um provedor de identidade mantidos e configure por tenant: metadados, certificados com data de expiração monitorada e mapeamento de atributos e grupos para papéis.
2. Implemente a validação completa, o vínculo por identificador estável, a criação JIT com papéis mínimos e a desativação por SCIM com revogação de sessões e tokens.
3. Ofereça um fluxo de configuração testável (teste de conexão e prévia do mapeamento) e um procedimento de acesso de emergência, controlado e auditado.
4. Teste com provedores reais ou emuladores: asserção assinada válida, adulterada, expirada e de outro cliente, e-mail trocado, usuário removido no provedor, grupo alterado, certificado vencido e indisponibilidade do provedor.
5. Registre eventos de login federado e de provisionamento em `../security-audit-logging/SKILL.md`, sem expor asserções nem segredos.

## Entrega

Entregue os achados, a configuração por tenant (sem segredos), as correções, as evidências dos testes e o procedimento de onboarding, desligamento e emergência. Registre provedores e cenários ainda não testados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Quando o cliente remove um funcionário do provedor de identidade, o SCIM desativa a conta, as sessões e os tokens são revogados em minutos e o login local fica bloqueado. Teste que a asserção antiga desse usuário já não dá acesso.

## Skills relacionadas

- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) para acesso condicional e acesso privilegiado.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
