---
name: shopping-cart-and-price-quotes
description: "Use when implementing shopping carts, guest cart merges, price quote expiry, and server-side repricing before checkout. Use para implementar carrinhos, mesclagem após login, validade de cotações e recálculo de valores no servidor antes do checkout."
---

# Carrinho de compras e cotação de preço

## Parte 1 — Leitura e planejamento

1. Identifique a propriedade dos carrinhos de visitantes e contas, a identidade dos itens, as moedas e canais suportados e as fontes oficiais de preços, descontos, impostos, frete e disponibilidade. Defina como itens correspondentes se mesclam e o tratamento de itens incompatíveis ou indisponíveis.
2. Especifique quais totais são estimativas, quando cotações expiram e quais mudanças exigem nova confirmação. Mapeie a transição da revisão do carrinho e cotação aceita para a sessão de pagamento. Em modo somente leitura, entregue o contrato de propriedade, mesclagem e cotação.

## Parte 2 — Implementação e validação

1. Associe o carrinho de visitante a uma sessão verificada ou credencial opaca e verifique propriedade em cada alteração. Mescle o carrinho atual com a conta autenticada uma única vez com operação atômica ou versionada. Preserve itens compatíveis, aplique limites de quantidade e informe ajustes ou rejeições.
2. Calcule valores a partir das fontes oficiais no servidor. Emita uma cotação versionada vinculada ao titular, revisão do carrinho, moeda, destinos e opções escolhidas, com prazo de validade. Revalide elegibilidade e disponibilidade no checkout. Reutilize [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md) quando o fluxo exigir reserva de unidades.
3. Quando as condições mudarem, devolva uma cotação atualizada e apresente as diferenças relevantes. Exija aceite do novo total antes de passar a cotação para [payment-checkout-integration](../payment-checkout-integration/SKILL.md). Vincule a sessão de pagamento à revisão aceita e impeça duplicatas em novas tentativas.
4. Teste mesclagem repetida, atualização concorrente, mudança de preço ou estoque, cotação expirada, moedas incompatíveis e novas tentativas de checkout. Entregue os contratos de carrinho e cotação, a implementação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Altere um preço enquanto o carrinho de visitante está aberto. Após o login, mescle os itens compatíveis sem duplicação, mostre o novo total e exija confirmação antes de criar a sessão de pagamento.

Em instalação parcial, use verificações equivalentes de estoque e pagamento e registre as pendências.
