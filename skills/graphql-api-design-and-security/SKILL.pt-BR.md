---
name: graphql-api-design-and-security
description: "Use when designing, reviewing, or hardening GraphQL APIs, including schema design, resolver performance, query cost limits, field-level authorization, and persisted queries. Use para projetar, revisar e proteger APIs GraphQL: esquema, desempenho de resolvers, limites de custo, autorização por campo e persisted queries."
---

# Design e segurança de APIs GraphQL

Esta skill trata das particularidades do GraphQL. Compatibilidade de contratos fica em `../api-contract-compatibility/SKILL.md`, documentação e SDKs em `../api-documentation-and-sdks/SKILL.md` e limites de tráfego em `../rate-limiting-and-backpressure/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Identifique o servidor e as bibliotecas GraphQL, a federação ou o gateway, os clientes (web, móvel, terceiros) e se o esquema é público ou interno. Levante o esquema, as consultas reais mais frequentes e as mutações com efeito financeiro, de segurança ou administrativo.
2. Avalie o desenho do esquema: nomes e tipos de domínio, nulabilidade, paginação por cursor, erros tipados, campos que expõem detalhes internos e política de depreciação em vez de remoção. Verifique que mutações recebem entradas específicas e retornam o estado resultante.
3. Avalie o desempenho dos resolvers: consultas N+1, ausência de agrupamento de leituras por requisição, chamadas repetidas a serviços e campos caros disponíveis sem limite. Compare latência e número de consultas ao banco por operação.
4. Avalie a superfície de abuso: profundidade e complexidade de consulta, aliases e lotes de operações que contornam limites, introspecção em produção, mensagens de erro detalhadas, sugestões de campos e subscrições sem controle de conexões.
5. Avalie a autorização: se a verificação ocorre por campo e por objeto no resolver ou na camada de domínio, e não apenas na rota. Verifique acesso a objetos de outros tenants por identificadores e campos aninhados.

Em **modo somente leitura**, entregue a matriz `operação ou campo | risco | controle existente | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Agrupe leituras por requisição com um carregador por entidade e preserve a ordem e o escopo de autorização de cada chamada. Limite a paginação e exija argumentos de limite nos campos de lista.
2. Imponha limites de profundidade, complexidade estimada por campo e quantidade de operações por requisição, com o custo medido e não apenas contado. Para clientes próprios, use persisted queries ou lista de operações permitidas. Para API pública, combine o custo da consulta com a cota por identidade.
3. Aplique autorização no resolver ou na camada de domínio, por objeto e por campo, usando a identidade e o tenant do contexto, e não dados da consulta. Desative a introspecção e as sugestões de campos quando o esquema não for público e normalize os erros sem detalhes internos.
4. Para subscrições, autentique a conexão, autorize cada assinatura, limite o número por cliente e valide a revogação durante a conexão aberta.
5. Valide com dados sintéticos e contas de teste de tenants distintos. Cubra consultas profundas, aliases repetidos, lotes grandes, acesso a objetos de outro tenant por campo aninhado, mutação com entrada inválida e N+1 medido antes e depois. Confirme que as operações legítimas continuam dentro do orçamento de latência e transforme cada caso em teste de regressão.

## Entrega

Entregue o esquema revisado, a política de limites, as regras de autorização, as medições de desempenho e os testes. Registre operações, clientes e subscrições ainda não verificados, e a estratégia de depreciação para os clientes existentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma consulta de pedidos com itens e produtos, meça as consultas ao banco, aplique um carregador por entidade e confirme que a mesma consulta, feita por um usuário de outro tenant, retorna erro de autorização nos campos aninhados. Teste uma consulta com aninhamento além do limite e confirme a recusa.

## Skills relacionadas

- [rest-api-design](../rest-api-design/SKILL.md) para APIs HTTP/REST.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
