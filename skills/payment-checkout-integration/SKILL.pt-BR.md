---
name: payment-checkout-integration
description: "Use when designing, implementing, or testing provider-backed checkout for one-time payments and subscriptions. Use também para projetar, implementar e testar checkout com provedor de pagamento para cobranças únicas e assinaturas."
---

# Checkout e integração de pagamentos

## Parte 1 — Leitura e planejamento

1. Leia o fluxo de compra, os modelos de pedido e assinatura, as integrações existentes e a documentação oficial do provedor. Identifique moedas, métodos de pagamento, prazos de confirmação e suporte a recorrência por método.
2. Mapeie pagamentos avulsos e checkout de assinaturas. Defina as fontes de verdade para preço, cobrança, pedido e acesso. Documente as transições de estados, incluindo pagamento pendente, aprovado, recusado ou expirado, além de estornos parciais e totais.
3. Escolha checkout hospedado ou componentes tokenizados do provedor. Mapeie os dados que passam pelo projeto, os segredos por ambiente e as responsabilidades sobre autenticação do pagamento e tratamento de dados.
4. Entregue um plano com contratos de API, eventos do provedor, critérios de aceite e estratégia de conciliação. Encerre aqui quando o pedido for de diagnóstico.

## Parte 2 — Implementação e testes

1. Crie sessões de checkout no servidor a partir do pedido ou plano autorizado. Resolva preço e moeda no servidor e associe cada sessão à conta e ao registro interno. Preserve a mesma chave de idempotência nas tentativas da mesma operação.
2. Use o modo avulso para compras únicas e o modo recorrente para assinaturas. Reutilize o fluxo existente de renovação e inadimplência. Mantenha segredos no servidor e use a integração oficial do provedor para evitar que dados de cartão passem pelo backend ou pelos logs.
3. Verifique a assinatura de webhooks conforme a documentação do provedor. Persista os eventos com deduplicação e trate entregas fora de ordem com transições válidas ou consulta à API do provedor. Atualize pedido, assinatura ou acesso após confirmação autenticada do estado. Use o retorno do navegador para exibir o andamento.
4. Implemente estornos autorizados, limite o valor ao saldo reembolsável e proteja a operação contra repetição. Concilie cobranças e estornos com pedidos e registros financeiros usando identificadores do provedor. Registre divergências com contexto de diagnóstico e sem dados sensíveis.
5. Teste no sandbox pagamentos aprovados, recusados, pendentes e expirados, checkouts abandonados, notificações repetidas ou fora de ordem, assinatura inicial e falha de renovação, além de estornos parciais e totais. Verifique isolamento entre contas e recuperação após timeout sem cobranças duplicadas.
6. Entregue as alterações e as evidências de validação. Documente como acompanhar pagamentos pendentes, falhas de webhook e divergências de conciliação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um checkout com provedor de pagamento, crie a sessão no servidor, confirme o pagamento pelo webhook assinado e não pela página de retorno, trate eventos duplicados e teste no ambiente de teste do provedor.

## Skills relacionadas

- [subscription-billing](../subscription-billing/SKILL.md) para renovação, cobrança por consumo e inadimplência.
- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) para registros contábeis e trilha de auditoria.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) para a emissão fiscal após a confirmação do pagamento.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) para cobranças Pix e boleto, webhooks e conciliação bancária no Brasil.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md).

Consulte [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md).

Consulte [shopping-cart-and-price-quotes](../shopping-cart-and-price-quotes/SKILL.md).
