---
name: subscription-billing
description: "Use when reviewing, designing, implementing, or testing fixed-price subscriptions and usage-based billing (e.g. recurring subscription plans, proration on upgrade or downgrade, free trial, renewal, per-usage charges). Use também para revisar, projetar, implementar e testar assinaturas de preço fixo e cobrança por uso (p. ex.: assinatura recorrente, cobrança proporcional em upgrade ou downgrade, teste grátis, renovação e cancelamento)."
---

# Cobrança recorrente e assinaturas

Use a Parte 1 para leitura e planejamento. Use a Parte 2 quando o pedido incluir implementação e testes. Valide regras comerciais e estados de cobrança com o responsável pelo produto.

## Parte 1 — Leitura e planejamento

- Inventarie planos, versões de preços, moedas, ciclos, fusos, testes gratuitos, cancelamentos, descontos, créditos e regras de acesso. Identifique fontes de verdade para assinatura, consumo, fatura e pagamento. Defina quando o acesso muda em cada transição.
- Para preço fixo, defina renovação, upgrades, downgrades e cálculo proporcional. Para consumo, defina unidade, origem, agregação, faixas, franquias e início e fim da janela de medição. Especifique o tratamento de eventos atrasados, duplicados e correções após o fechamento da fatura.
- Documente regras de precisão e arredondamento, limites, tratamento de pagamentos recusados, tentativas de cobrança e estados pendentes. Compare a capacidade do provedor com o contrato do produto e entregue o plano, exemplos de faturas e critérios de aceitação.

Em **modo somente leitura**, entregue estados de cobrança, regras comerciais e riscos de cobrança indevida no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

- Reutilize o provedor e o SDK do projeto. Versione planos e preços, preservando as condições aplicáveis a assinaturas existentes. Modele transições explícitas e diferencie acesso ao produto, estado da assinatura, fatura e pagamento.
- Para consumo, registre evento, conta, instante, unidade e quantidade. Atribua uma identidade estável no ponto de origem, deduplique e agregue por janela. Fixe a versão da tarifa usada e preserve evidências do fechamento. Trate ajustes tardios conforme a política aprovada, com rastreabilidade.
- Valide e processe webhooks com [transactional-inbox](../transactional-inbox/SKILL.md). Trate eventos fora de ordem e consulte o estado do provedor quando houver conflito ou resposta indeterminada. Use identidade estável na criação de assinaturas, faturas e ajustes conforme [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
- Reconcilie itens, totais, créditos e pagamentos com a fonte de verdade. Quando houver ledger, vincule movimentações confirmadas conforme [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md). Preserve credenciais e dados de pagamento.
- Em sandbox, teste renovação, upgrade proporcional, cancelamento, pagamento recusado, duplicatas, ordem de eventos, limites de faixas e consumo recebido antes e depois do fechamento. Confira valores, saldo e acesso em cada transição. Entregue código, configuração, exemplos verificados e pendências. Cobranças reais e mudanças de produção exigem autorização para a operação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um plano com mensalidade e consumo adicional, simule um upgrade no meio do ciclo e um evento de uso entregue duas vezes. Confira o valor proporcional, a faixa de consumo, a fatura resultante e o momento em que o acesso muda. Reenvie um webhook e confirme que o resultado permanece consistente.

## Skills relacionadas

- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) para integrar o checkout de pagamento.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) para definir o que cobrar antes de implementar.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
