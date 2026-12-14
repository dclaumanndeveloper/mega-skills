---
name: vector-search-and-embedding-indexes
description: "Use when designing, operating, or tuning vector indexes for semantic and hybrid search, including embedding lifecycle, index parameters, metadata filtering, and re-indexing. Use para projetar, operar e ajustar índices vetoriais de busca semântica e híbrida: ciclo dos embeddings, parâmetros do índice, filtros por metadados e reindexação."
---

# Busca vetorial e índices de embeddings

Esta skill trata do **índice vetorial e do seu ciclo de vida**. A resposta fundamentada com citações fica em `../rag-and-grounded-answers/SKILL.md`, a busca textual em `../application-search-and-relevance/SKILL.md` e a troca de provedor em `../ai-provider-migration/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o caso de uso e as metas: tipo de consulta, volume de vetores, taxa de escrita, latência por percentil, recall esperado e custo. Identifique o armazenamento (extensão do banco relacional, banco vetorial dedicado ou mecanismo de busca), a versão e as dimensões do modelo de embeddings.
2. Levante a origem e o ciclo dos dados: como os documentos são divididos em trechos, que metadados acompanham cada vetor (origem, versão, idioma, tenant, permissões), como atualizações e exclusões chegam ao índice e qual é o atraso. Verifique se o modelo de embeddings e a versão ficam registrados em cada vetor.
3. Meça a qualidade e o desempenho atuais com um conjunto de consultas de referência: recall e precisão dos primeiros resultados, latência, uso de memória e tempo de construção do índice. Identifique filtros por metadados que degradam o recall, resultados de outro tenant e vetores de documentos já excluídos ou sem permissão.

Em **modo somente leitura**, entregue as medições de referência e a matriz `requisito | estado atual | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Escolha o tipo de índice (exato, aproximado por grafo ou por quantização) pelo volume, pela memória disponível e pela meta de recall, e ajuste os parâmetros de construção e de consulta com experimentos medidos no conjunto de referência. Use a mesma métrica de distância com a qual o modelo foi treinado e normalize os vetores quando exigido.
2. Combine busca vetorial e textual (híbrida) quando termos exatos importarem, como códigos e nomes, com uma estratégia de fusão e reclassificação avaliada em consultas reais. Aplique filtros por metadados e por permissão no próprio índice ou antes do retorno, e teste o recall com filtros seletivos.
3. Garanta o isolamento e a exclusão: separe tenants por coleção, partição ou filtro obrigatório validado no servidor, e propague exclusões e revogações de acesso ao índice, inclusive em reconstruções, conforme `../privacy-rights-and-consent-management/SKILL.md`.
4. Planeje a reindexação quando o modelo de embeddings, a divisão em trechos ou o esquema mudarem: construa um índice paralelo, compare a qualidade no conjunto de referência, troque o tráfego gradualmente e mantenha a reversão. Registre o modelo e a versão por vetor e nunca misture espaços vetoriais diferentes no mesmo índice.
5. Valide com dados sintéticos ou autorizados: recall e latência após a carga em escala, inserção e exclusão concorrentes, consultas filtradas, falha durante a reindexação e recuperação a partir de backup. Monitore o atraso de indexação, o recall amostrado, a latência e o custo, e repita a avaliação quando os dados ou o modelo mudarem.

## Entrega

Entregue a configuração do índice, o conjunto de referência e as métricas antes e depois, a política de filtros e de isolamento, o plano de reindexação e reversão e o monitoramento. Registre volumes, filtros e idiomas ainda não medidos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao trocar a divisão dos documentos em trechos, construa um índice paralelo, compare o recall em consultas de referência com e sem filtro de tenant, mude o tráfego aos poucos e mantenha o índice anterior até confirmar a qualidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
