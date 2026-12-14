---
name: product-catalog-and-variants
description: "Use when designing product catalogs, SKU variants, bundles, and publication across sales channels. Use para modelar catálogos de produtos, variantes de SKU, kits e publicação por canais."
---

# Catálogos de produtos e variantes

## Parte 1 — Leitura e planejamento

Inventarie famílias de produtos, SKUs vendáveis, atributos, componentes de kits e identificadores nos canais. Defina origem de cada campo, combinações permitidas, unidades e requisitos de publicação. Em modo somente leitura, entregue o modelo e a matriz de compatibilidade por canal.

## Parte 2 — Implementação e validação

1. Atribua identidades estáveis a produtos e SKUs e imponha unicidade às combinações normalizadas de atributos. Modele componentes e quantidades de kits. Referencie o estoque pelo SKU e preserve o histórico com a descrição e a versão registradas no pedido.
2. Modele rascunho, ativo e aposentado e acompanhe a publicação por canal. Valide campos de cada canal, concilie o mapeamento e a entrega por versão e impeça publicações atrasadas de reativar SKUs aposentados. Preserve consulta ao histórico para consumidores autorizados.
3. Teste variantes duplicadas, alteração de kit, falha parcial de publicação, entrega fora de ordem e aposentadoria de variante presente em pedidos antigos. Entregue esquema, fluxo de publicação, decisões de migração ou compatibilidade e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Aposente uma variante de tamanho em duas lojas e confirme que novos pedidos não podem comprá-la e que itens antigos continuam legíveis.

- [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md)
- [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
