---
name: data-visualization-and-dashboards
description: "Use when designing, reviewing, or building charts and dashboards: choosing chart types, encoding data honestly, layout, filters, performance, accessibility, and data correctness. Use para projetar, revisar ou construir gráficos e dashboards: escolha do tipo de gráfico, codificação honesta dos dados, layout, filtros, desempenho, acessibilidade e correção dos dados."
---

# Visualização de dados e dashboards

Esta skill trata de **como os dados são apresentados e lidos**. Definição de métricas fica em `../analytics-semantic-layer/SKILL.md`, eventos e funis de produto em `../product-analytics-instrumentation/SKILL.md`, acesso aos dados em `../analytics-data-access-governance/SKILL.md`, qualidade em `../data-quality-validation/SKILL.md`, interface geral em `../frontend-design/SKILL.md` e acessibilidade web em `../accessibility-audit-and-remediation/SKILL.md`.

Para representar valores e séries temporais pelo som, use [data-sonification-and-auditory-graphs](../data-sonification-and-auditory-graphs/SKILL.md).

Para simular daltonismo e corrigir informações que dependem da cor, use [color-vision-accessibility-remediation](../color-vision-accessibility-remediation/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o público e as decisões que o painel deve apoiar: perguntas que precisa responder, quem o usa, com que frequência e em que dispositivo. Um dashboard sem decisão associada vira ruído.
2. Confirme a origem e o significado de cada métrica (definição, filtro, período, fuso, atraso de atualização) com a camada semântica, em vez de recalcular regras em cada gráfico, e registre divergências entre painéis.
3. Revise a escolha dos gráficos pela pergunta: comparação (barras), tendência (linhas), composição (barras empilhadas com cuidado), distribuição (histograma) e relação (dispersão). Evite pizza com muitas fatias, eixos truncados que exageram diferenças, escalas duplas, 3D e cores sem significado.
4. Revise a leitura: título que diz o que o gráfico mostra, unidades, período e fonte visíveis, comparações com meta ou período anterior, destaque do que importa e poucos elementos por tela.
5. Revise acessibilidade e desempenho: contraste e paletas seguras para daltonismo, informação não só por cor, alternativas em texto ou tabela, navegação por teclado, tempo de carregamento e consultas pesadas por filtro.

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar painéis.

## Parte 2 — Implementação e validação

1. Construa a partir de uma consulta ou modelo versionado, com a métrica vinda da camada semântica, e registre filtros padrão, período e fuso.
2. Aplique o desenho: hierarquia clara (resumo no topo, detalhe abaixo), consistência de cores e escalas entre gráficos, rótulos diretos em vez de legendas distantes e estados vazios e de erro explícitos.
3. Valide a correção: compare números com uma consulta independente ou com a fonte, teste filtros combinados, períodos de borda e dados ausentes, e confirme o que acontece com dados atrasados.
4. Otimize o desempenho com agregações pré-calculadas, limites de linhas, cache e carregamento sob demanda, e meça o tempo por interação.
5. Controle o acesso por perfil (linha e coluna, quando houver dados sensíveis) e documente a finalidade, os donos, a frequência de atualização e a revisão periódica para aposentar painéis sem uso.

## Entrega

Entregue o painel ou as recomendações, as definições das métricas, as evidências de conferência dos números, o resultado de acessibilidade e desempenho e o que ficou sem verificar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um painel de vendas com um gráfico de pizza de dez regiões e eixo truncado, troque por barras ordenadas com eixo iniciado em zero, mostre a meta como linha de referência, adicione uma tabela alternativa e confirme que o total bate com a consulta da fonte.

## Skills relacionadas

- [web-canvas-and-3d-graphics](../web-canvas-and-3d-graphics/SKILL.md) para visualizações 3D ou com muitos elementos em Canvas e WebGL.
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md) para levar gráficos a uma apresentação.
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) para a análise por trás dos gráficos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
