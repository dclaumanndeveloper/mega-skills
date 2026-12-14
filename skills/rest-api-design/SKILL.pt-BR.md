---
name: rest-api-design
description: "Use when designing or reviewing the shape of HTTP/REST APIs: resources and URLs, methods and status codes, error format, pagination, filtering, idempotency, and conventions. Use para projetar ou revisar o desenho de APIs HTTP/REST: recursos e URLs, métodos e códigos de status, formato de erro, paginação, filtros, idempotência e convenções."
---

# Desenho de APIs HTTP/REST

Esta skill define **como a API é modelada e se comporta**. Compatibilidade entre versões fica em [api-contract-compatibility](../api-contract-compatibility/SKILL.md), a documentação e os SDKs em [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md), GraphQL em [graphql-api-design-and-security](../graphql-api-design-and-security/SKILL.md), limites de uso em [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) e autorização em [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia a API existente, o domínio e os consumidores. Identifique os recursos (substantivos do domínio), suas relações e os casos de uso que precisam de ação própria, como "cancelar pedido". Defina nomes consistentes, no plural, e uma hierarquia rasa de URLs.
2. Revise o uso dos métodos: `GET` sem efeitos colaterais, `POST` para criar ou executar ações, `PUT` e `PATCH` com semântica clara, `DELETE` idempotente. Confira os códigos de status: 201 com `Location`, 204 sem corpo, 400 e 422 para entrada inválida, 401 e 403 distintos, 404, 409 para conflito e 429 para limite.
3. Revise o formato de erro: estrutura única e estável (por exemplo, o padrão de problemas em JSON), código legível por máquina, mensagem útil sem detalhes internos e identificador de correlação.
4. Revise coleções: paginação por cursor para dados que mudam, limite máximo, ordenação e filtros documentados e com campos permitidos, e busca sem expor campos não autorizados. Revise tipos e formatos: datas em padrão internacional, valores monetários sem ponto flutuante, enumerações e nulos.
5. Revise operações não idempotentes: ofereça chave de idempotência para criações e cobranças, e `ETag` ou versão para atualizações concorrentes.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Defina o contrato primeiro, em OpenAPI, e gere ou valide a implementação contra ele. Padronize erros, paginação e filtros em um ponto central em vez de repetir por rota.
2. Valide toda entrada no servidor (tipos, tamanhos, enumerações) e retorne os erros por campo. Não retorne mais dados do que o consumidor precisa e evite expor identificadores sequenciais quando isso facilitar enumeração.
3. Torne as mudanças compatíveis: acrescente campos opcionais em vez de alterar significados, e use [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para verificar quebras no CI. Defina a política de versionamento e de descontinuação antes da primeira versão pública.
4. Aplique cabeçalhos de cache e de segurança adequados, compressão e limites de tamanho de corpo e de tempo de resposta. Registre cada requisição com o identificador de correlação, sem dados sensíveis.
5. Teste os caminhos de sucesso e de erro, paginação nos limites, filtros inválidos, repetição de requisições com a mesma chave de idempotência, atualização concorrente e respostas a entrada maliciosa.

## Entrega

Entregue o contrato OpenAPI, as convenções adotadas, as alterações, os testes de contrato e as decisões de compatibilidade e de versionamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um recurso de pedidos, use `POST /orders` com chave de idempotência e resposta 201, `GET /orders` paginado por cursor com limite máximo, `409` para atualização com versão antiga e erros padronizados com código e identificador de correlação.

## Skills relacionadas

- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para detectar mudanças que quebram consumidores.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) para documentar e gerar clientes a partir do contrato.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para repetição segura de operações.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) para oferecer a API como produto.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
