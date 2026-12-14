---
name: durable-ai-workflows
description: "Use when implementing or auditing resumable AI batch pipelines and long-running interactive agent tasks. Use ao implementar execução durável, retomada e controle de falhas em fluxos de IA."
---

# Execução durável de fluxos com IA

## Parte 1 — Leitura e planejamento

1. Mapeie etapas, entradas, dependências, resultados intermediários e efeitos externos. Para lotes, defina a unidade de progresso e a política de falha parcial. Para agentes interativos, identifique o estado necessário para retomar a tarefa e apresentar andamento ao usuário.
2. Defina estados, pontos de persistência, prazos, limites de tentativas, concorrência e cancelamento. Classifique efeitos pela possibilidade de repetição e reconciliação. Defina o comportamento quando um resultado externo ficar incerto.
3. Identifique quais versões de fluxo, configuração, prompts e dados precisam acompanhar a execução. Planeje como lidar com execuções em andamento durante atualizações. Em pedidos de auditoria, entregue o mapa, as lacunas e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Reutilize o orquestrador ou a infraestrutura de filas existente. Persista o estado antes de considerar uma etapa concluída. Vincule entradas e saídas a identificadores estáveis de execução e etapa. Se o orquestrador usar replay, mantenha a lógica de coordenação determinística e coloque chamadas a modelos e serviços nas atividades previstas.
2. Para lotes, registre o progresso por item ou bloco e limite a concorrência. Persista os resultados junto com o avanço do estado quando possível. Permita retomar itens pendentes e identifique falhas que exigem intervenção.
3. Para agentes interativos, vincule a execução à identidade e à sessão. Persista decisões relevantes, chamadas concluídas e pendências. Garanta que uma desconexão do cliente não encerre a tarefa por acidente e revalide a permissão antes de uma ação sensível na retomada.
4. Use chaves idempotentes para efeitos, trate posse concorrente com transições condicionais e reconcilie resultados incertos antes de repetir. Limite retentativas a falhas recuperáveis e respeite o prazo global. Aplique cancelamento entre etapas e registre efeitos já confirmados.
5. Teste queda antes e depois da persistência de progresso, inclusive após uma gravação externa, com retomada sem duplicação. Cubra concorrência, cancelamento, expiração, falhas parciais de lote e mudança de versão durante uma execução. Entregue os estados, evidências e instruções de recuperação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um lote que processa milhares de documentos com um modelo, grave o progresso de cada item, torne as chamadas idempotentes e teste a retomada após uma falha no meio sem reprocessar o que já terminou.

## Referência e skills relacionadas

- [Vercel — Workflow](https://useworkflow.dev/) para persistência e retomada de fluxos duráveis.
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) para agendamento e workers.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) para etapas que aguardam aprovação.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para efeitos externos e resultados incertos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
