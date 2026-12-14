---
name: engineering-metrics-and-delivery-performance
description: "Use when measuring and improving software delivery performance: deployment frequency, lead time, change failure rate, recovery time, flow metrics, and running retrospectives that lead to action. Use para medir e melhorar o desempenho da entrega de software: frequência de deploy, prazo de entrega, taxa de falha, tempo de recuperação, métricas de fluxo e retrospectivas que geram ações."
---

# Métricas de engenharia e desempenho de entrega

Esta skill trata de **medir como a equipe entrega**. O planejamento fica em [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md), a prontidão de uma versão em [release-readiness-review](../release-readiness-review/SKILL.md), a análise pós-incidente em [incident-response](../incident-response/SKILL.md), os objetivos de confiabilidade em [slo-and-error-budget](../slo-and-error-budget/SKILL.md) e a entrega progressiva em [progressive-delivery](../progressive-delivery/SKILL.md). Métricas descrevem o sistema de trabalho; não as use para avaliar indivíduos.

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo da medição (entregar mais rápido, com menos falhas, com menos espera) e quem usará os números para decidir o quê. Sem decisão associada, não meça.
2. Levante as quatro métricas de entrega: frequência de deploy, prazo entre o commit e a produção, taxa de mudanças que causam falha e tempo para restaurar o serviço. Defina de forma escrita o que conta como deploy, como falha e como início e fim do prazo.
3. Complemente com métricas de fluxo: tempo de ciclo, trabalho em andamento, tempo em espera (revisão, aprovação, ambiente), idade dos itens abertos e vazão. Procure onde o trabalho espera, não onde as pessoas trabalham devagar.
4. Verifique a qualidade dos dados: fontes (repositório, CI, sistema de implantação, rastreador de incidentes), lacunas, dados manuais e o que muda se a definição mudar. Use medianas e percentis, não só médias.
5. Reveja os efeitos colaterais: números usados como meta individual levam a manipulação. Verifique se há métricas de contrapeso (qualidade, bem-estar, satisfação).

Em **modo somente leitura**, entregue os achados sobre as métricas atuais no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Automatize a coleta a partir das ferramentas existentes e publique um painel simples com tendência, sem comparar pessoas. Registre as definições no próprio painel.
2. Analise os gargalos pelos dados: onde o tempo de ciclo se acumula, quais mudanças falham mais, o que atrasa a recuperação. Escolha uma melhoria por vez, com hipótese e métrica de resultado.
3. Conduza retrospectivas regulares com um formato fixo: dados primeiro, o que funcionou, o que atrapalhou, e no máximo duas ações com dono e prazo. Revise as ações da retrospectiva anterior antes de abrir novos temas.
4. Faça análises pós-incidente sem culpar pessoas: linha do tempo, fatores contribuintes, o que ajudou e o que ações de prevenção mudam no sistema, conforme [incident-response](../incident-response/SKILL.md).
5. Reavalie periodicamente: a melhoria alterou a métrica esperada? As métricas ainda orientam decisões? Retire as que ninguém usa.

## Entrega

Entregue as definições das métricas, o painel ou relatório com a tendência, os gargalos identificados, as ações de melhoria com dono e prazo e o registro das retrospectivas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o prazo entre o commit e a produção é de duas semanas, mapeie onde o trabalho espera, descubra que a revisão e a aprovação manual somam dez dias, automatize a aprovação de mudanças de baixo risco e acompanhe a queda do prazo.

## Skills relacionadas

- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para planejar com base no ritmo observado.
- [slo-and-error-budget](../slo-and-error-budget/SKILL.md) para metas de confiabilidade em conjunto com as de entrega.
- [progressive-delivery](../progressive-delivery/SKILL.md) para reduzir o risco de cada mudança publicada.
- [engineering-okrs-and-one-on-ones](../engineering-okrs-and-one-on-ones/SKILL.md) para transformar resultados em metas do time e acompanhar pessoas sem ranqueá-las.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
