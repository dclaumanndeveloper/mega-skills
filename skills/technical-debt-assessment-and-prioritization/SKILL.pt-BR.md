---
name: technical-debt-assessment-and-prioritization
description: "Use when identifying, measuring, and prioritizing technical debt in a codebase or system, and turning it into a justified repayment plan. Use para identificar, medir e priorizar dívida técnica em um código ou sistema e transformá-la em um plano de pagamento justificado."
---

# Avaliação e priorização de dívida técnica

Esta skill trata de **decidir o que pagar, em que ordem e por quê**. Modernização de monólitos e extração de serviços ficam em `../incremental-legacy-modernization/SKILL.md`, código e dados sem uso em `../unused-code-and-data-cleanup/SKILL.md`, escolha entre alternativas de arquitetura em `../architecture-tradeoff-analysis/SKILL.md`, atualização de dependências em `../dependency-update-automation/SKILL.md` e testes em `../automated-regression-testing/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o escopo e o contexto de negócio: que sistemas, que metas dos próximos meses e quais dores a equipe sente (lentidão para entregar, bugs recorrentes, medo de mexer em certas áreas, incidentes).
2. Levante a dívida com evidências, não só opiniões: áreas com muitas alterações e muitos bugs (histórico do controle de versão e do rastreador de incidentes), cobertura de testes baixa nessas áreas, complexidade e acoplamento, dependências desatualizadas ou sem suporte, ferramentas de build lentas e documentação ausente. Classifique cada item: código, arquitetura, testes, infraestrutura, dependências ou processo.
3. Distinga dívida deliberada e prudente (atalho consciente com plano) de dívida acidental, e registre quando foi assumida, por quê e o que custa continuar adiando.
4. Estime para cada item o **custo de manter** (horas perdidas, incidentes, risco de segurança, atraso em entregas, medido ou estimado com premissas explícitas), o **benefício de pagar**, o **esforço e o risco** de pagar e as dependências entre itens.
5. Priorize pelo retorno e pelo risco: itens em áreas que mudam com frequência, que bloqueiam metas do negócio ou que trazem risco de segurança ou de continuidade vêm antes de itens feios, mas estáveis e raramente tocados.

Em **modo somente leitura**, entregue o inventário e a priorização, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o código.

## Parte 2 — Implementação e validação

1. Transforme os itens prioritários em trabalhos pequenos, com resultado verificável (por exemplo, reduzir o tempo de build, remover um módulo problemático, cobrir uma área crítica com testes) e critério de pronto.
2. Reserve uma capacidade fixa e visível nas entregas (por exemplo, parte de cada ciclo) ou vincule o pagamento às funcionalidades que passam pela área, em vez de depender de um grande projeto de refatoração.
3. Antes de refatorar, proteja o comportamento com testes de caracterização, faça mudanças pequenas e reversíveis e valide a equivalência, conforme `../differential-testing-and-migration-validation/SKILL.md` quando houver migração.
4. Meça o efeito depois do pagamento (tempo de entrega, defeitos, incidentes, build) e ajuste o plano. Registre o que foi aceito conscientemente como dívida, com dono e data de revisão.
5. Evite registrar tudo: mantenha uma lista curta e atualizada, e descarte itens que o contexto tornou irrelevantes.

## Entrega

Entregue o inventário com evidências, a priorização com custos e premissas, o plano de pagamento, os critérios de pronto, as métricas de acompanhamento e as decisões de aceitar a dívida.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um módulo de pagamentos concentra metade dos bugs e quase ninguém quer alterá-lo, cubra seu comportamento atual com testes de caracterização, extraia a parte mais confusa em pequenos passos ligados às próximas funcionalidades e confirme que os incidentes nessa área diminuem ao longo dos meses.

## Skills relacionadas

- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para incluir a dívida técnica no backlog e no roadmap.
- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) para executar a refatoração com segurança.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
