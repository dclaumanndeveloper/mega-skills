---
name: exploratory-data-analysis-and-statistics
description: "Use when exploring a dataset to answer a question: profiling data, forming and testing hypotheses, choosing statistical methods, quantifying uncertainty, and reporting reproducible findings in notebooks or scripts (e.g. explore a dataset, statistical significance, hypothesis tests, confidence intervals in a notebook). Use para explorar um conjunto de dados e responder a uma pergunta: perfil dos dados, hipóteses, escolha de métodos estatísticos, incerteza e relatório reprodutível em notebooks ou scripts (p. ex.: explorar um conjunto de dados, significância estatística, testes de hipótese, intervalos de confiança em notebook)."
---

# Análise exploratória de dados e estatística

Esta skill trata de **responder perguntas com dados existentes**. Experimentos controlados ficam em [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), a qualidade e validação de dados em [data-quality-validation](../data-quality-validation/SKILL.md), gráficos e painéis em [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md), amostragem reprodutível em [reproducible-data-sampling](../reproducible-data-sampling/SKILL.md) e modelos preditivos em [machine-learning-development](../machine-learning-development/SKILL.md).

Para apurar reportagens de interesse público com dados e cálculos rastreáveis, use [data-journalism-and-investigative-reporting](../data-journalism-and-investigative-reporting/SKILL.md).

Para selecionar estudos e sintetizar evidências em revisão sistemática, use [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Reescreva a pergunta de forma verificável ("o desconto aumenta a recompra em 90 dias?") e registre a decisão que a resposta apoia, a população de interesse, o período e o que seria uma resposta útil. Anote o que já se acredita para reconhecer viés de confirmação.
2. Descreva a origem dos dados: como foram coletados, quem entra e quem fica de fora, definições de cada campo, mudanças de definição no tempo, fuso horário, unidades e nível de agregação. Use [data-quality-validation](../data-quality-validation/SKILL.md) para validar o que for crítico.
3. Faça o perfil dos dados antes de qualquer teste: tamanho, tipos, valores ausentes e como são representados, duplicatas, valores impossíveis, distribuições, valores atípicos e relações entre variáveis. Registre cada decisão de limpeza com o motivo e o impacto.
4. Liste as hipóteses antes de olhar os resultados e o método de cada uma (comparação de grupos, associação, tendência). Defina o nível de significância, o tamanho de efeito relevante para o negócio e quantas comparações serão feitas, para controlar o risco de achar padrões por acaso.

## Parte 2 — Implementação e validação

1. Trabalhe em notebook ou script versionado, com a semente de aleatoriedade, as versões das bibliotecas e os dados de origem registrados, para que outra pessoa reproduza o resultado do começo ao fim.
2. Escolha o método pelo tipo de dado e pela pergunta, verificando as suposições: testes para proporções ou médias, métodos não paramétricos quando a distribuição for assimétrica, regressão para controlar variáveis, e análise de séries quando houver ordem no tempo. Prefira intervalos de confiança e tamanhos de efeito a um valor-p isolado.
3. Ajuste para comparações múltiplas e separe a análise exploratória (gera hipóteses) da confirmatória (testa hipóteses definidas antes). Resultados encontrados explorando livremente precisam ser confirmados em outros dados.
4. Desconfie de causalidade: correlação não implica causa. Procure variáveis de confusão, viés de seleção, viés de sobrevivência e o paradoxo de Simpson (a tendência se inverte ao separar por grupo). Quando a decisão exigir causa, proponha um experimento ou um desenho quase-experimental.
5. Comunique com clareza: a resposta primeiro, o tamanho do efeito com a incerteza, as limitações, o que não foi analisado e um gráfico por ideia, conforme [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md). Evite linguagem mais forte que a evidência.
6. Revise o resultado com um colega ou com um segundo método (verificação de robustez) antes de apresentar, e guarde o notebook com a conclusão e os dados usados.

## Entrega

Entregue a pergunta e a decisão apoiada, a descrição e a limpeza dos dados, as hipóteses e os métodos, os resultados com intervalos e tamanho de efeito, as limitações, o notebook ou script reprodutível e as próximas análises recomendadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para saber se um desconto aumenta a recompra, defina a janela de 90 dias, limpe duplicatas e pedidos cancelados registrando o impacto, compare os grupos com intervalo de confiança do efeito, verifique se clientes que receberam desconto já compravam mais antes e conclua com a ressalva de que só um experimento prova a causa.

## Skills relacionadas

- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para provar causalidade com experimento.
- [data-quality-validation](../data-quality-validation/SKILL.md) para validar os dados antes de analisar.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) para comunicar os resultados com gráficos honestos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
