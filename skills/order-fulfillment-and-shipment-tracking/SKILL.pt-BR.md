---
name: order-fulfillment-and-shipment-tracking
description: "Use when implementing order fulfillment, split shipments, carrier labels, and package tracking with partial deliveries. Use para implementar expedição, remessas divididas, etiquetas de transportadora e rastreamento com entregas parciais."
---

# Expedição e rastreamento de pedidos

## Parte 1 — Leitura e planejamento

1. Mapeie pedidos, quantidades por item, estoque alocado, locais de expedição, pacotes e referências das transportadoras. Defina quando o pedido se divide, como os itens são vinculados aos pacotes e quem controla cada estado da separação à entrega. Use [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md) para alocação e movimentos de estoque.
2. Diferencie emissão da etiqueta, coleta, trânsito, entrega, cancelamento e exceções da transportadora. Derive o estado do pedido dos pacotes e das quantidades exigidas, incluindo entrega parcial. Em modo somente leitura, entregue o contrato de expedição e a matriz de exceções.

## Parte 2 — Implementação e validação

1. Crie remessas e etiquetas com identificadores estáveis de operação. Se a chamada à transportadora expirar após o envio, consulte pela referência da transportadora ou da loja antes de repetir. Persista o rastreio e os itens de cada pacote. Marque a expedição a partir do evento de coleta ou equivalente.
2. Verifique notificações, preserve a referência original e deduplique por conta da transportadora e identificador do evento. Normalize estados com um mapeamento versionado. Concilie eventos atrasados, conflitantes ou ausentes com a transportadora. Registre correções autorizadas de forma explícita e preserve o histórico original.
3. Recalcule o estado do pedido pelos resultados dos pacotes e pelas quantidades restantes. Trate cancelamento antes da coleta e interceptação após a coleta conforme seus fluxos. Publique atualizações ao cliente de forma idempotente e restrinja endereços e detalhes de rastreio a acessos autorizados.
4. Teste pedidos divididos, emissão repetida de etiqueta, timeout, eventos duplicados ou fora de ordem, exceções de entrega e pacotes cancelados. Confira estados exibidos ao cliente e quantidades com os registros do depósito e da transportadora. Entregue o fluxo, o mapeamento, o procedimento de conciliação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Divida um pedido em dois pacotes. Entregue um e processe um evento de trânsito antigo do outro. O pedido permanece parcialmente entregue até que todos os itens exigidos tenham entrega confirmada.

Em instalação parcial, use verificações equivalentes de estoque e registre as integrações pendentes.

Consulte [order-returns-and-exchanges](../order-returns-and-exchanges/SKILL.md).
