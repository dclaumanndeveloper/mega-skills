---
name: long-running-operation-architecture
description: "Use when designing long-running asynchronous operations with HTTP 202, status polling, progress, cancellation and checkpoint recovery. Use para projetar operações assíncronas de longa duração com acompanhamento de progresso, cancelamento e retomada por checkpoints."
---

# Operações assíncronas de longa duração

## Parte 1 — Leitura e diagnóstico

1. Levante duração, limites de conexão, clientes, etapas, efeitos irreversíveis e retenção de resultados. Identifique onde o usuário pode perder a conexão e como reencontra a operação após novo login.
2. Modele as transições entre pendente, em execução, cancelamento solicitado, cancelada, concluída e falha. Defina quem pode iniciar, consultar, cancelar e recuperar resultados em cada organização. Registre pontos seguros de interrupção e critérios de conclusão parcial.
3. Compare consulta periódica, eventos de servidor e webhooks conforme a conectividade dos clientes. Mantenha um registro durável de estado para recuperar notificações perdidas.

Em **modo somente leitura**, entregue o diagnóstico e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar sistemas ou injetar falhas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Valide a solicitação e persista a operação e a intenção de enfileirar na mesma transação antes de responder HTTP 202 Accepted com identificador e Location. Vincule a chave de idempotência ao titular, organização e conteúdo. Em repetição idêntica retorne a operação existente e rejeite conteúdo divergente para a mesma chave.
2. Autorize cada consulta e retorne estado, versão, etapa, unidades confirmadas, última atualização e link protegido para resultado ou erro sanitizado. Informe percentual apenas com total conhecido. Oriente o intervalo de consulta com Retry-After e documente a expiração do resultado.
3. Salve em cada checkpoint a versão da entrada e a posição confirmada junto com os efeitos locais. Para efeitos externos, use identificadores estáveis por etapa e reconcilie resultados incertos antes de repetir. Retome do último ponto confirmado sem descartar falhas parciais.
4. Aceite o pedido de cancelamento de forma idempotente e valide a versão ao mudar o estado. O executor confirma a parada em um ponto seguro. Se a conclusão já venceu a disputa, preserve o resultado. Registre efeitos irreversíveis e compensações pendentes.
5. Publique a notificação após persistir o estado terminal. Elimine entregas duplicadas por evento e permita nova consulta. Em testes isolados, simule perda da resposta inicial, reinício durante um lote, corrida entre conclusão e cancelamento, notificação perdida e consulta por outro cliente. Verifique um único resultado terminal e ausência de efeitos duplicados.

Entregue o contrato da API, diagrama de estados, implementação, testes e plano de reversão que preserve consultas e operações em andamento.

### Exemplo

Para uma importação de longa duração, devolva HTTP 202, acompanhe o progresso e reinicie o executor após o terceiro checkpoint. Confirme a retomada sem duplicar linhas e teste o cancelamento durante o lote seguinte.

## Skills relacionadas

- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) para filas e executores.
- [rest-api-design](../rest-api-design/SKILL.md) para convenções HTTP.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para efeitos incertos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
