---
name: order-returns-and-exchanges
description: "Use when managing item-level merchandise returns, inspections, exchanges, and authorized refunds. Use para implementar devoluções de mercadorias, inspeções, trocas e estornos autorizados por item."
---

# Devoluções e trocas de pedidos

## Parte 1 — Leitura e planejamento

Mapeie elegibilidade, versões da política, prazos, itens e pacotes originais e responsáveis autorizados. Defina estados de solicitação, aprovação, trânsito, recebimento, inspeção, liquidação e encerramento. Em modo somente leitura, entregue o mapa de estados e as regras de quantidade.

## Parte 2 — Implementação e validação

1. Reserve atomicamente as unidades devolvíveis por item do pedido para impedir que pedidos simultâneos excedam a quantidade entregue. Registre motivo, condição e resultado da inspeção por unidade ou lote. Mantenha itens em quarentena indisponíveis até a destinação autorizada.
2. Registre reintegração, reparo, descarte ou rejeição como movimentos autorizados. Em trocas, reserve o substituto separadamente e defina o tratamento de indisponibilidade. Calcule estornos autorizados a partir do pagamento e rateio originais, incluindo descontos e cobranças conforme a política. Concilie resultados incertos antes de repetir.
3. Teste devolução parcial entre pacotes, recebimento duplicado, solicitações concorrentes, inspeção reprovada, substituto sem estoque e timeout no estorno. Confira efeitos no saldo e na contabilidade e entregue evidências, fluxo e exceções pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Devolva um item de um pedido com dois pacotes e confirme que só o item recebido e aprovado volta ao estoque e gera estorno.

- [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md)
- [payment-checkout-integration](../payment-checkout-integration/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
