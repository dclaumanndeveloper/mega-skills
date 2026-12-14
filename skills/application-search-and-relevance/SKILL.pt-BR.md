---
name: application-search-and-relevance
description: "Use when implementing or tuning application search with database full-text search or dedicated search engines. Use ao planejar, implementar ou avaliar busca interna, indexação e relevância."
---

# Busca interna e relevância de resultados

## Parte 1 — Leitura e planejamento

1. Leia o esquema, as fontes de dados, as permissões e os pontos de entrada da busca. Identifique os idiomas, os campos pesquisáveis, os filtros, a ordenação, a paginação e o comportamento esperado quando não houver resultados.
2. Monte um conjunto de consultas representativas com resultados esperados. Inclua nomes exatos, sinônimos relevantes, acentos, erros de digitação e filtros combinados. Defina critérios para relevância nos primeiros resultados, latência p95 e atraso aceitável de atualização do índice.
3. Compare a busca textual nativa do banco e motores dedicados, como OpenSearch ou Meilisearch, com base nas capacidades reais da stack, no volume, na frequência de atualizações e no custo operacional. Escolha a abordagem para o projeto e registre como medir seus limites.
4. Mapeie onde as permissões devem ser aplicadas e quais campos podem aparecer em sugestões, trechos, contagens e facetas. Entregue diagnóstico, critérios de aceite e plano de implementação. Encerre nesta etapa quando o pedido for somente de revisão.

## Parte 2 — Implementação e testes

1. Para busca no banco, use os recursos de texto do dialeto e índices compatíveis com os filtros. Parametrize as consultas, use ordenação com critério de desempate estável e verifique o plano de execução com volume representativo.
2. Para motor dedicado, use identificadores estáveis e mantenha o sistema de origem como fonte de verdade. Planeje carga inicial, atualizações e exclusões idempotentes, com controle de versão para eventos atrasados. Valide a reconstrução do índice e preveja troca reversível de versão quando a ferramenta oferecer suporte.
3. Aplique isolamento por conta e permissões no servidor antes de retornar resultados, facetas, contagens ou sugestões. Trate revogações e exclusões enquanto o índice estiver atrasado. Se a projeção de permissões ficar desatualizada, confirme a autorização em uma fonte atual ou restrinja a resposta.
4. Para autocompletar, use índice por prefixo ou sugestores do motor, aplique debounce e cancele requisições antigas no cliente, limite o número de sugestões, respeite as permissões, ordene por popularidade e relevância sem expor termos sensíveis de outros usuários e trate consultas vazias, muito curtas e com erros de digitação. Meça a latência por tecla digitada. Ajuste pesos, analisadores, sinônimos e tolerância a erros com as consultas de referência. Compare a qualidade antes e depois dos ajustes. Valide paginação, atualização, exclusão, reprocessamento, falha do serviço e ausência de acesso entre contas.
5. Entregue as alterações, os resultados de relevância e latência e os procedimentos de operação. Acompanhe consultas sem resultado, erros e atraso do índice com cuidado para evitar a retenção desnecessária de dados pessoais de busca.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a busca de produtos retorna resultados irrelevantes, comece pela busca textual do banco, monte um conjunto de consultas com resultados esperados, ajuste pesos e sinônimos e meça a relevância antes e depois.

## Skills relacionadas

- [recommendation-and-ranking-systems](../recommendation-and-ranking-systems/SKILL.md) para recomendação por comportamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
