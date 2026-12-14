---
name: oauth-app-consent-governance
description: "Use when reviewing, approving, narrowing, or revoking third-party OAuth app grants in SaaS tenants. Use para revisar, aprovar, reduzir ou revogar concessões OAuth a aplicativos de terceiros em ambientes SaaS."
---

# Governança de aplicativos OAuth de terceiros

## Parte 1 — Leitura e diagnóstico

1. Inventarie aplicativos e integrações no Microsoft 365, Google Workspace, GitHub ou serviço equivalente. Registre identificadores estáveis, editor, organização ou locatário, responsável interno, usuários ou instalações afetados e data da última revisão.
2. Mapeie consentimentos de usuário ou administrador, escopos delegados, permissões de aplicativo e outras concessões específicas da plataforma. Inclua delegação em todo o domínio ou instalações de GitHub Apps quando aplicáveis e mantenha explícito o tipo de acesso. Diferencie permissões pedidas, concedidas e efetivas.
3. Relacione cada permissão a dados, operações e finalidade aprovados. Verifique origens de evidência e dependências como tarefas agendadas. Use ausência de atividade como sinal para revisão e confirme a necessidade com responsáveis antes de remover acessos raros.
4. Confirme na documentação o efeito de remover consentimento, revogar tokens ou desativar uma integração. Identifique a janela residual de acesso, mecanismos de propagação e os procedimentos suportados para reduzir privilégios e restabelecer operações.

Em **modo somente leitura**, entregue a matriz `aplicativo | concessão | acesso efetivo | finalidade | responsável | decisão proposta`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Configure aprovação para novas integrações e ampliações de escopo conforme os controles da plataforma. Valide editor, identificador, finalidade e permissões solicitadas. Registre aprovações, exceções, validade e responsável sem armazenar tokens.
2. Reduza concessões em etapas. Quando a plataforma exigir nova autorização, substitua a concessão pelo conjunto aprovado e verifique se acessos anteriores deixaram de existir. Reavalie permissões delegadas e de aplicativo, inclusive por caminhos distintos da mesma integração.
3. Em ambiente autorizado e isolado, use aplicativo e dados de teste para verificar operações permitidas e recusas esperadas. Após a revogação, teste novas autorizações, renovação e tokens já emitidos, conforme a plataforma. Confirme o resultado no recurso protegido, registre o tempo de propagação e valide o comportamento de tarefas enfileiradas ou agendadas.
4. Após cada etapa, verifique a saúde das integrações autorizadas e as permissões em cada locatário afetado. Prepare recuperação por responsável autorizado, limitada ao escopo aprovado. Monitore solicitações de escopo novo, aplicativos sem responsável e exceções a vencer.

## Entrega

Entregue inventário, decisões, mudanças, evidências sanitizadas e plano de reversão ou nova autorização. Registre lacunas de visibilidade e janelas residuais observadas ou ainda não verificadas.

Consulte `../authentication-and-session-management/SKILL.md` para sessões da aplicação e `../cloud-iam-least-privilege/SKILL.md` para acesso a recursos de nuvem. Em instalação parcial, use os controles nativos do serviço e o fluxo de aprovação do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao revisar os aplicativos de terceiros de um tenant, liste as concessões e os escopos, remova os sem uso e os com permissões excessivas e confirme com os responsáveis antes de revogar.
