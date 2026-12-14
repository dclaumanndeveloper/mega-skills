---
name: dual-control-and-approval-workflows
description: "Use when implementing or auditing maker-checker workflows, dual control, separation of duties and approval thresholds for business transactions. Use ao revisar ou implementar dupla aprovação, segregação de funções e alçadas por valor e risco em operações de negócio."
---

# Dupla aprovação e segregação de funções

## Parte 1 — Leitura e diagnóstico

1. Reúna a política vigente, organograma de alçadas, delegações, rotas, filas e registros anonimizados. Siga uma operação crítica da solicitação ao efeito final, inclusive em lotes e integrações.
2. Monte uma matriz por organização, operação, faixa de valor, moeda e risco. Registre solicitante, aprovadores elegíveis por etapa, ordem, número de pessoas distintas, prazo e regra de rejeição. Diferencie uma pessoa solicitando e outra aprovando de duas aprovações independentes além do solicitante.
3. Compare a matriz com as decisões reais do servidor. Procure conflitos por acúmulo de papéis, contas da mesma pessoa, substituições e delegações. Identifique faixas sem cobertura e regras de agregação para operações fracionadas. Marque limites desconhecidos para decisão do responsável.

Em **modo somente leitura**, entregue a matriz e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere regras nem autorize transações. Em revisão ou auditoria completa, entregue e confira relatórios `.md` e `.pdf` conforme project-review-router. Em instalação isolada, renderize o Markdown localmente com resumo, evidências, severidade, ações e limites. Informe falhas de geração.

## Parte 2 — Implementação e testes

1. Calcule as alçadas no servidor com valores monetários exatos e política versionada. Bloqueie a execução quando faltar regra aplicável. Mostre aos aprovadores a versão imutável da solicitação com destino, valor, moeda, motivo e demais dados relevantes.
2. Registre decisões autenticadas por pessoa, organização, etapa e versão. Impeça autoaprovação e contagem repetida da mesma pessoa, inclusive por delegação. Exija a ordem e o quórum definidos em cada nível. Rejeição definitiva, expiração ou revogação antes da execução bloqueiam a versão.
3. Ao mudar dados da operação, invalide os votos e submeta nova versão. Antes de executar, revalide política, elegibilidade, prazo e quórum. Se a política aplicável mudou, recalcule as alçadas e solicite nova aprovação.
4. Serialize a decisão final, a revogação e a reserva de execução na mesma solicitação. Registre atomicamente a transição de aprovada para em execução e uma intenção única por operação. Em filas, confira a versão antes do efeito. Reutilize a chave de idempotência e reconcilie resultados incertos antes de repetir. Após o efeito, encaminhe eventual reversão como operação separada.
5. Registre autor, aprovadores, delegações, política, versão, horários, motivos e resultado em trilha protegida. Notifique os responsáveis sobre pendências, decisões e vencimentos sem expor dados sensíveis. Exija autenticação para decidir.
6. Automatize testes isolados abaixo, no limite e acima de cada alçada. Cubra mudança de risco, autoaprovação, voto duplicado, etapa fora de ordem, troca de beneficiário, perda de papel e expiração. Dispute o último voto com revogação e execute dois consumidores em paralelo. Confirme que há no máximo um efeito e nenhum quando a revogação vence.

Entregue a matriz versionada, mudanças, testes e plano de reversão que preserve o bloqueio de pedidos pendentes.

### Exemplo

Se um reembolso exigir aprovação da gerência e depois do financeiro, valide que a mesma pessoa com ambos os papéis só vota uma vez. Ao trocar o destino após o primeiro voto, exija novamente as duas etapas.

## Skills relacionadas

- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para permissões por organização.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) para autorizar ferramentas de agentes de IA.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reconciliar efeitos externos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
