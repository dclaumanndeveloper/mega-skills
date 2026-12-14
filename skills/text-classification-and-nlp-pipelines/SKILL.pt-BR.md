---
name: text-classification-and-nlp-pipelines
description: "Use when building or reviewing text classification, entity extraction, topic or sentiment analysis, and other NLP pipelines, choosing between classic models, embeddings, and LLMs, and evaluating them. Use para construir ou revisar classificação de texto, extração de entidades, análise de tópicos ou sentimento e outros pipelines de PLN, escolhendo entre modelos clássicos, embeddings e LLMs, e avaliando-os."
---

# Classificação de texto e pipelines de PLN

Esta skill trata de **extrair estrutura ou rótulos de texto livre em escala**. O ciclo geral de modelos fica em [machine-learning-development](../machine-learning-development/SKILL.md), a qualidade de rótulos em [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md), a extração de campos de documentos em [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md), a busca semântica em [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) e saídas estruturadas de LLM em [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina a decisão que o texto apoia (rotear tickets, detectar spam, extrair nomes e valores), as classes ou campos, o volume, a latência e o custo aceitáveis, e o custo de cada tipo de erro. Defina o idioma e as variações (gírias, erros de digitação, mistura de idiomas).
2. Reúna uma amostra representativa e rotulada, separada em treino, validação e teste sem vazamento entre eles (inclusive textos quase duplicados e mesma pessoa ou conversa). Meça a concordância dos rótulos antes de treinar.
3. Escolha a abordagem pelo custo e pela dificuldade: regras e dicionários para padrões fixos, modelos clássicos sobre TF-IDF como linha de base, embeddings com classificador leve, ajuste de um modelo de linguagem pequeno, ou um LLM com instruções e exemplos. Compare sempre com a linha de base simples.
4. Planeje a avaliação: precisão, revocação e F1 por classe (não só a acurácia média), matriz de confusão, desempenho por idioma e por subgrupo, calibração da confiança e um conjunto de casos difíceis.
5. Mapeie privacidade: dados pessoais no texto, retenção, envio a provedores externos e anonimização prévia conforme [data-loss-prevention](../data-loss-prevention/SKILL.md).

## Parte 2 — Implementação e validação

1. Construa o pré-processamento mínimo necessário (normalização de espaços e de Unicode, tratamento de idioma, remoção de ruído) e versione-o junto com o modelo. Evite remover o que carrega significado, como negações.
2. Treine e compare as abordagens com os mesmos dados e métricas, registre o custo por mil textos e a latência, e escolha a mais simples que cumpre o requisito.
3. Para LLM, fixe o formato de saída com validação, use exemplos revisados, trate respostas inválidas e meça a variação entre execuções. Use um limiar de confiança e encaminhe os casos incertos para revisão humana.
4. Analise os erros por categoria, corrija as causas (rótulos ruins, classe ambígua, dados faltantes) e reavalie no conjunto de teste uma única vez ao final.
5. Monitore em produção: distribuição das classes, queda de confiança, mudança de vocabulário e amostras revisadas por pessoas, com plano de retreino e de reversão.

## Entrega

Entregue o problema e as métricas, a comparação das abordagens com custo e latência, o modelo ou prompt versionado, os limiares, o fluxo de revisão humana, o monitoramento e as limitações conhecidas por idioma e por classe.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para rotear tickets de suporte em seis categorias, compare TF-IDF com regressão logística, embeddings com classificador e um LLM, escolha a opção mais barata que atinge o F1 exigido nas classes raras e envie à revisão os textos com confiança abaixo do limiar.

## Skills relacionadas

- [machine-learning-development](../machine-learning-development/SKILL.md) para treino, implantação e monitoramento de modelos.
- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) para guias de anotação e concordância.
- [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) para embeddings e busca por similaridade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
