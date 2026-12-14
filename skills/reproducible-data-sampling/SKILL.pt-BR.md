---
name: reproducible-data-sampling
description: "Use when a data audit or validation requires a reproducible sample, coverage of rare groups, or a population estimate with uncertainty. Use ao planejar e validar amostragem de dados."
---

# Amostragem reproduzível para auditoria de dados

## Parte 1 — Leitura e diagnóstico

1. Defina a pergunta, a população, a unidade de análise e o período. Distinga pedidos de itens e pessoas de eventos. Identifique a versão da base, exclusões, duplicatas, dados ausentes e unidades agrupadas que compartilham a mesma origem.
2. Escolha amostragem aleatória, estratificada ou por conglomerados conforme o desenho. Para estimativas, defina probabilidades de inclusão, precisão desejada, nível de confiança e tamanho da amostra. Para investigar anomalias já conhecidas, use uma seleção direcionada e limite as conclusões aos casos selecionados.
3. Defina tamanhos da população e da amostra por estrato, inclusive para grupos raros. Separe análise por grupo da estimativa global. Registre limitações de cobertura ou de resposta. Em modo somente leitura, entregue o desenho, as hipóteses e o plano de execução.

## Parte 2 — Implementação e validação

1. Selecione sobre snapshot ou versão fixada e aplique um método determinístico com semente ou hash de uma chave estável, conforme a ferramenta. Registre filtros, chave, desempate, semente, método, versão e contagens. Restrinja o acesso ao manifesto e selecione apenas os campos necessários.
2. Confira unicidade da unidade, cobertura e distribuição por estrato. Repita a seleção com os mesmos parâmetros e verifique as mesmas unidades. Teste estrato menor que a meta, duplicatas, chave ausente e mudanças na ordem de leitura.
3. Para uma estimativa probabilística, aplique pesos coerentes com as probabilidades de inclusão. Por exemplo, em amostragem aleatória simples dentro de cada estrato, use o tamanho da população dividido pelo tamanho amostrado naquele estrato. Calcule incerteza com um método compatível com estratos, conglomerados e frações amostrais quando relevantes. Evite aplicar estimativas populacionais a uma seleção direcionada.
4. Valide com um conjunto pequeno de resultado conhecido. Confira que a inclusão adicional de um grupo raro não desloca a estimativa global por causa de sua participação na amostra. Quando a unidade for o pedido e a seleção partir de seus itens, teste se pedidos maiores não ganham probabilidade indevida. Use `data-quality-validation` para as regras verificadas e registre as limitações de inferência.

Entregue o plano, o manifesto reproduzível, a cobertura, os pesos e as estimativas com suas limitações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para auditar 2 milhões de transações, defina a população e o período, use uma amostra estratificada com semente registrada, inclua os grupos raros por estrato, calcule o intervalo de confiança da taxa de erro e salve a lista dos identificadores sorteados para que outra pessoa reproduza a amostra.
