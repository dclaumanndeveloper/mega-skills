---
name: data-lineage-catalog
description: "Use when mapping data lineage, assessing upstream or downstream impact, or building and refreshing a data catalog from project metadata (e.g. who uses this column or table, upstream and downstream impact, data catalog, document where data comes from). Use também para mapear linhagem de dados, analisar impacto e auditar ou atualizar catálogos de dados (p. ex.: quem usa esta coluna ou tabela, impacto a montante e a jusante, catálogo de dados, documentar a origem dos dados). Use for field-level impact analysis across pipelines and dashboards."
---

# Linhagem e catálogo de dados

Gere mapas sob demanda e mantenha inventários atualizados conforme o escopo. Mostre de onde vêm os dados, como são transformados e quais ativos os consomem.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Inventariar ativos e fontes

- Confirme projeto, ambiente, ativo ou coluna de interesse, direção da análise e acessos autorizados. Detecte bancos, pipelines, APIs, eventos, dashboards e modelos de IA. Reutilize o catálogo ou padrão de metadados do projeto quando disponível.
- Use metadados de catálogos, manifests do dbt, consultas, definições de pipelines, contratos e registros de execução autorizados. Preserve credenciais e dados pessoais. Colete identificadores, definições e metadados necessários, mantendo amostras de dados e parâmetros sensíveis fora do catálogo.
- Identifique cada ativo por origem, ambiente e nome qualificado. Registre tipo, proprietário conhecido, descrição, versão, fonte de evidência e data da última observação.

## 2. Mapear dependências e impacto

- Registre arestas da origem ao consumidor com tipo de relação, transformação e evidência. Para cada aresta, indique se foi observada em execução, declarada em configuração ou inferida pelo código. Identifique lacunas causadas por SQL dinâmico, código externo ou acesso indisponível.
- Mapeie até o nível de coluna quando a evidência sustentar esse nível de detalhe. Preserve relações verificadas apenas no nível de tabela ou serviço. Diferencie os fluxos de produção e homologação.
- Para um pedido sob demanda, percorra as dependências relevantes e entregue um grafo Mermaid ou uma tabela navegável. Se houver mudança proposta, liste os consumidores afetados, os responsáveis conhecidos e as verificações pertinentes. Use [data-quality-validation](../data-quality-validation/SKILL.md) para regras de qualidade e [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para contratos.

## 3. Atualizar o catálogo automaticamente

- Configure um executor persistente autorizado, uma frequência e um destino com acesso adequado. Versione a configuração. Use identificadores estáveis para atualizar ativos e vínculos sem duplicação. Registre versão, cobertura e estado de cada coleta.
- Preserve dados da última coleta bem-sucedida quando uma fonte estiver indisponível. Marque-os como desatualizados e registre o motivo. Só marque um ativo como removido após confirmar a remoção em uma coleta completa ou por evidência equivalente.
- Teste a primeira coleta, uma mudança de dependência e uma falha parcial. Verifique que uma reexecução produz o mesmo inventário e que o mecanismo registra falhas ou atrasos. Se faltar executor ou credencial persistente, entregue a configuração e identifique o que falta para ativá-la.

## 4. Entregar

Inclua mapa, inventário ou relatório de impacto, ambiente, fontes, revisão, dependências verificadas e lacunas, reportando riscos e inconsistências no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Para o catálogo contínuo, informe a frequência, o estado da última execução e quais fontes foram verificadas. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de alterar `orders.total`, siga a coluna até o pipeline que a calcula, a API que a publica e os dashboards que a agregam. Se um dashboard estiver ligado à tabela, mas sem evidência de uso da coluna, registre a dependência no nível da tabela e indique a verificação que falta antes da mudança.

## Skills relacionadas

- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) para a linhagem dos dados dos modelos registrados.
- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) para publicar e governar produtos de dados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
