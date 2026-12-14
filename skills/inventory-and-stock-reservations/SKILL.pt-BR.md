---
name: inventory-and-stock-reservations
description: "Use when managing stock balances by location and implementing reservations, expiration, cancellations, or inventory transfers. Use para gerir estoque por local e implementar reservas, expiração, cancelamentos e transferências."
---

# Gestão de estoque e reservas por local

## Parte 1 — Leitura e planejamento

1. Identifique a fonte oficial por SKU, local e unidade. Mapeie entradas, expedições, ajustes, transferências, devoluções e reservas. Defina saldos físico, reservado, comprometido, indisponível e disponível para promessa e indique quando cada saldo muda.
2. Defina identidade, relógio de expiração e transições de criação, confirmação, liberação e atendimento da reserva. Combine como tratar pagamento confirmado após expiração e atendimento parcial. Em modo somente leitura, entregue o modelo de saldos e estados, com os requisitos de conciliação.

## Parte 2 — Implementação e validação

1. Reserve unidades com verificação de disponibilidade e atualização atômicas. Use IDs estáveis e transições idempotentes. Derive o cache de disponibilidade da fonte oficial e verifique nela o saldo ao reservar.
2. Resolva a concorrência entre confirmação e expiração com uma transição condicional. Trate novas tentativas e resultados incertos de pagamento com [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Libere cada reserva uma única vez e aplique a política acordada para pagamentos tardios.
3. Registre movimentos auditáveis. Controle o saldo em trânsito até o recebimento, evite disponibilidade duplicada e concilie os saldos com os movimentos do depósito e as reservas abertas. Registre divergências e movimentos de ajuste autorizados.
4. Teste concorrência pela última unidade, eventos repetidos, pagamento após expiração, cancelamento parcial e transferência interrompida. Confirme os saldos por local e valide a conciliação com dados representativos. Entregue a implementação, as regras de reserva, os mapas de movimentos e saldos e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Execute dois checkouts para a última unidade de um depósito. Confirme que apenas uma reserva é criada e que sua expiração devolve exatamente uma unidade ao saldo disponível.

Em instalação parcial, use verificações equivalentes de conciliação e registre as lacunas.

Consulte [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md).

Consulte [product-catalog-and-variants](../product-catalog-and-variants/SKILL.md).
