---
name: cloud-iam-least-privilege
description: "Use when reviewing effective AWS, Azure, or Google Cloud IAM access and narrowing grants safely. Use para revisar acessos efetivos de IAM na nuvem e aplicar menor privilégio sem interromper operações necessárias."
---

# Menor privilégio em IAM de nuvem

## Parte 1 — Leitura e diagnóstico

1. Inventarie contas, assinaturas, projetos, grupos, papéis, identidades de serviço, federação e acessos entre ambientes. Use acesso de leitura e ferramentas nativas para coletar políticas e evidências de uso.
2. Trace a permissão efetiva de cada caso com as regras do provedor. Considere herança, políticas de recurso, negações, limites organizacionais e delegação ou impersonação. Registre o que o analisador ou simulador não cobre.
3. Relacione permissões a tarefas e responsáveis. Use histórico de atividade para priorizar a revisão e valide separadamente rotinas raras, como fechamento, restauração e emergência. Defina uma matriz de ações e recursos permitidos e negados, incluindo os acessos entre contas ou projetos.

Em **modo somente leitura**, entregue o inventário, as evidências e o plano priorizado. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Versione as políticas no fluxo existente de infraestrutura como código. Reduza escopo por ação, recurso e condição suportada. Separe acesso humano de identidades de serviço e prefira concessões temporárias para operações administrativas quando houver suporte.
2. Compare o antes e o depois com analisadores nativos. Confirme o resultado em ambiente isolado com identidades de teste e recursos descartáveis. Verifique operações necessárias, recusas previstas e acessos residuais por grupos, herança ou concessões de recurso.
3. Valide o acesso emergencial por um caminho independente antes de reduzir papéis administrativos. Ensaie autenticação forte onde suportada, escopo e duração aprovados, registro de uso e revogação ou expiração. Preserve uma identidade autorizada para reverter a mudança.
4. Aplique em etapas, começando por um conjunto limitado de identidades. Observe recusas inesperadas e teste jobs agendados e sessões novas e existentes conforme a propagação e a validade das credenciais. Use critérios de interrupção acordados e confirme o acesso efetivo após cada etapa.

## Entrega

Entregue a matriz de acesso efetivo, o diff das políticas, os resultados dos testes e o procedimento de reversão. Documente lacunas de visibilidade e exceções com responsável e prazo de revisão.

Consulte `../secrets-and-credential-management/SKILL.md` para credenciais e `../ci-cd-workflow-hardening/SKILL.md` para identidades de deploy. Em instalação parcial, use os controles nativos do provedor e as práticas já adotadas no projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um papel com acesso administrativo usado por um job de backup, levante as ações realmente usadas, crie uma política restrita a elas, aplique em um ambiente de teste e confirme que o backup continua funcionando.
