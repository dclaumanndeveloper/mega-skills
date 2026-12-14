---
name: agile-planning-and-estimation
description: "Use when planning iterative software delivery: shaping and prioritizing a backlog, slicing work, estimating, forecasting delivery, and maintaining a roadmap. Use para planejar a entrega iterativa de software: organizar e priorizar o backlog, fatiar o trabalho, estimar, prever entregas e manter um roadmap."
---

# Planejamento ágil, estimativa e roadmap

Esta skill trata de **como planejar e acompanhar o trabalho de uma equipe**. O levantamento de requisitos e o desenho da solução ficam em [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md), a transformação de especificação em código em [spec-to-implementation](../spec-to-implementation/SKILL.md), a dívida técnica em [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) e a prontidão de uma versão em [release-readiness-review](../release-readiness-review/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Leia o estado atual: backlog, quadro, histórico de itens concluídos, prazos assumidos, capacidade da equipe, dependências externas e como o trabalho é acompanhado hoje. Identifique itens grandes demais, vagos, duplicados ou sem dono.
2. Verifique a qualidade de cada item: resultado esperado para o usuário ou o negócio, critérios de aceite verificáveis, tamanho que cabe em poucos dias e dependências conhecidas. Itens sem critério de aceite não estão prontos para entrar em uma iteração.
3. Meça o ritmo real com dados observados (itens concluídos por período, tempo de ciclo, itens em andamento ao mesmo tempo), não com a velocidade desejada. Calcule a variação para falar em faixas de prazo e não em uma data única.
4. Revise a priorização: critério explícito (valor, urgência, risco, custo de adiar), quem decide, e itens que ficam parados por falta de decisão. Separe compromissos firmes de intenções.

Em **modo somente leitura**, entregue os achados sobre o planejamento atual no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Fatie o trabalho em entregas verticais pequenas que passam por todas as camadas e podem ser demonstradas, em vez de dividir por camada técnica. Cada fatia deve ter um critério de aceite e poder ser concluída em poucos dias.
2. Estime de forma coerente com o contexto: tamanhos relativos (pequeno, médio, grande) ou contagem de itens quando os itens são parecidos. Compare com o histórico, registre as hipóteses e trate a incerteza explicitamente, com faixas, em vez de falsa precisão.
3. Preveja a entrega com o ritmo observado (por exemplo, simulação com o histórico de itens por semana) e apresente probabilidades ("85% de chance até a semana 12"). Reveja a previsão a cada iteração com dados novos.
4. Mantenha o roadmap por resultados e horizontes (agora, próximo, depois), não por datas fixas para tudo. Registre o que mudou e por quê, e sinalize dependências e riscos que afetam o prazo.
5. Defina limites de trabalho em andamento, uma cadência de refinamento e uma regra para o que entra no meio da iteração, com a troca do que sai.
6. Teste o plano com os dados: confira se os itens da próxima iteração estão prontos, se a capacidade cobre o compromisso e se as dependências estão resolvidas.

## Entrega

Entregue o backlog refinado com critérios de aceite, a priorização com o critério usado, a previsão com faixas e hipóteses, o roadmap por horizontes e as decisões e riscos em aberto com responsáveis.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma equipe que atrasa toda entrega, meça o tempo de ciclo das últimas 12 semanas, fatie o épico em fatias verticais de até três dias, preveja a entrega com faixa de probabilidade e atualize o roadmap por horizonte.

## Skills relacionadas

- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) para definir o que construir antes de planejar.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) para incluir dívida técnica na priorização.
- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para acompanhar o ritmo e a qualidade da entrega.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) para levar o feedback ao backlog com evidência.
- [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) para decidir o que entra no backlog e a ordem, antes de estimar.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
