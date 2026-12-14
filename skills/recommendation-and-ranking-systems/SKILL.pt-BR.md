---
name: recommendation-and-ranking-systems
description: "Use when designing, building, or evaluating recommendation and personalized ranking systems: candidate generation, ranking, cold start, diversity, feedback loops, and offline and online evaluation. Use para projetar, construir ou avaliar sistemas de recomendação e ranqueamento personalizado: geração de candidatos, ranqueamento, partida a frio, diversidade, ciclos de retroalimentação e avaliação offline e online."
---

# Sistemas de recomendação e ranqueamento

Esta skill trata de **sugerir itens por comportamento e contexto**. A busca por consulta explícita fica em [application-search-and-relevance](../application-search-and-relevance/SKILL.md), o ciclo geral de modelos em [machine-learning-development](../machine-learning-development/SKILL.md), experimentos em [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), eventos de produto em [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) e vetores em [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina onde a recomendação aparece, o objetivo de negócio (conversão, retenção, descoberta) e as métricas de sucesso e de proteção, como reclamações, devoluções ou queda de diversidade. Defina o que é um item, um usuário e um sinal de interesse.
2. Levante os dados: interações (visualização, clique, compra, avaliação), catálogo e atributos, contexto, volume, atraso dos dados e sinais implícitos versus explícitos. Verifique viés: itens populares dominam e itens novos nunca aparecem.
3. Escolha a abordagem pelo volume e pela maturidade: regras e populares por segmento como linha de base, filtragem por conteúdo, fatoração de matrizes ou embeddings para candidatos e um modelo de ranqueamento sobre os candidatos. Compare sempre com a linha de base simples.
4. Planeje a partida a frio de usuários e itens novos (populares, conteúdo, perguntas iniciais, exploração controlada), a privacidade (consentimento, minimização, opção de desativar a personalização) e as regras de negócio (estoque, idade, elegibilidade).

Em **modo somente leitura**, entregue os achados sobre uma recomendação existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Separe a geração de candidatos, o ranqueamento e as regras finais, para medir e ajustar cada etapa. Garanta tempo de resposta compatível com a página e uma alternativa quando o serviço falhar.
2. Avalie offline com divisão por tempo (treinar no passado, testar no futuro, sem vazamento) e métricas de ranqueamento (precisão e revocação no topo, nDCG), além de cobertura e diversidade do catálogo.
3. Valide online com experimento controlado, conforme [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), observando as métricas de proteção e o efeito de longo prazo, não só o clique imediato.
4. Combata os ciclos de retroalimentação: acrescente exploração, diversidade e frescor, penalize repetição e registre o que foi exibido para corrigir o viés de posição ao treinar.
5. Dê controle ao usuário (explicar por que foi recomendado, ocultar, desativar a personalização), exclua categorias sensíveis e verifique tratamento desigual entre grupos.
6. Monitore a qualidade em produção: distribuição das recomendações, cobertura, deriva dos dados e retreino programado, com reversão para a linha de base.

## Entrega

Entregue o objetivo e as métricas, a comparação das abordagens com a linha de base, o resultado offline e do experimento, o tratamento da partida a frio e da privacidade, o monitoramento e as limitações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma loja online, compare produtos populares por categoria com um modelo de candidatos por embeddings e um ranqueador, avalie com nDCG em dados do último mês, rode um experimento com 10% do tráfego e proteja a diversidade e as devoluções.

## Skills relacionadas

- [application-search-and-relevance](../application-search-and-relevance/SKILL.md) para busca por consulta explícita.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para validar o efeito com experimento.
- [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) para recuperar candidatos por similaridade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
