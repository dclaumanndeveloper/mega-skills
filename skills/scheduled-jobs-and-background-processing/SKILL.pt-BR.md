---
name: scheduled-jobs-and-background-processing
description: "Use when designing or implementing recurring schedules and asynchronous work with queues and workers. Use ao planejar, implementar ou revisar tarefas agendadas e processamento em segundo plano."
---

# Tarefas agendadas e processamento em segundo plano

Para distribuir cálculos intensivos em CPU entre workers locais, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia os pontos de disparo, agendadores, filas, workers e dependências do projeto. Para cada tarefa, documente o disparo, o escopo, os efeitos esperados, a duração, o volume e o prazo de execução.
2. Para tarefas periódicas, defina o fuso, o comportamento em mudanças de horário, o tratamento de janelas perdidas e a política de sobreposição. Para tarefas assíncronas, defina limites de concorrência, prazo de validade, tentativas, ordenação quando exigida e condições de cancelamento.
3. Localize efeitos que podem ocorrer duas vezes ou falhar parcialmente. Defina a identidade lógica da execução, o registro de progresso, o tratamento de resultados incertos e as métricas e alertas com critérios de aceite.
4. Entregue o inventário, as lacunas e o plano de implantação. Em pedidos de revisão, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize o agendador e a fila da stack quando atenderem aos requisitos. Gere uma identidade estável por ocorrência planejada e processe as ocorrências perdidas conforme a política definida. Em ambientes com réplicas, use registro durável ou restrição de unicidade para evitar disparos duplicados.
2. Para tarefas assíncronas, persista a solicitação e garanta sua publicação quando ela depender de uma mudança de negócio. Passe identificadores e dados mínimos ao worker. Confirme a mensagem após persistir o resultado ou um checkpoint recuperável.
3. Aplique idempotência aos efeitos e respeite limites de duração e concorrência. Renove o prazo de posse da tarefa quando necessário e impeça workers que perderam a posse de finalizar indevidamente. Para efeitos externos com resultado incerto, reconcilie o estado antes de repetir.
4. Separe falhas transitórias de falhas definitivas. Use retentativas limitadas com espera progressiva e variação aleatória, registre a causa final e preserve contexto suficiente para reprocessamento autorizado. No encerramento do worker, preserve o progresso recuperável.
5. Teste viradas de horário quando aplicável, janelas perdidas, sobreposição, disparos duplicados, aumento de fila, timeout, queda do worker após um efeito e recuperação sem duplicidade. Valide a pausa de agendamentos e o reprocessamento controlado.
6. Entregue as alterações, as evidências dos testes e instruções operacionais. Acompanhe atraso de disparo, idade das mensagens, duração, falhas definitivas e tarefas que excedem o prazo.

## Monitoramento de disparos e conclusões ausentes

1. Derive as ocorrências esperadas do agendamento versionado e do fuso em um monitor que execute de forma independente do agendador e do worker. Use identificadores estáveis e prazos explícitos de início e conclusão. Considere horário de verão, pausas autorizadas e janelas de manutenção.
2. Concilie ocorrências esperadas com registros persistidos de início e de resultado final. Diferencie disparo ausente, execução atrasada em andamento, falha definitiva e evidência indisponível. Agrupe retentativas na ocorrência original e registre conclusões tardias sem apagar o atraso.
3. Monitore o verificador por um sinal periódico e uma rota de alerta independentes. Em homologação, interrompa o agendador antes de uma ocorrência e confira o alerta de disparo ausente mesmo sem logs do job. Teste também worker travado, falha definitiva, pausa autorizada e recuperação. Registre roteamento, prazos e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um job que envia um relatório toda manhã, defina o fuso e o tratamento de janelas perdidas, impeça execuções duplicadas entre réplicas e teste a queda do worker no meio do processamento.

## Skills relacionadas

- [transactional-outbox](../transactional-outbox/SKILL.md) para publicação vinculada a mudanças de negócio.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reprocessamento e resultados incertos.
- [durable-ai-workflows](../durable-ai-workflows/SKILL.md) para executar fluxos de IA duráveis.
- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) para fluxos entre sistemas com ferramentas low-code.
- [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) para fusos, horário de verão e recorrência.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
