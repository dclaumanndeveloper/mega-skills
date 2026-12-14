---
name: marketplace-seller-payouts
description: "Use when implementing multi-seller allocation, commissions, payout eligibility, and settlement reconciliation. Use para implementar rateios entre vendedores, comissões, elegibilidade e conciliação de repasses."
---

# Repasses a vendedores de marketplace

## Parte 1 — Leitura e planejamento

Identifique contas no provedor, vínculos com vendedores, moedas, disponibilidade dos fundos, responsabilidade por taxas e calendário de repasses. Defina rateio, arredondamento e tratamento de impostos, estornos, disputas, reservas e saldos negativos. Em modo somente leitura, entregue o contrato de rateio e liquidação.

## Parte 2 — Implementação e validação

1. Persista um rateio versionado por item do pedido. Registre obrigações com vendedores, taxas e ajustes no razão existente. Concilie rateios e retenções com a transação de origem na mesma moeda e aplique arredondamento determinístico.
2. Calcule repasses elegíveis com saldos liquidados e reservas autorizadas. Crie uma operação por chave estável e impeça o consumo concorrente do mesmo saldo. Concilie requisições incertas e notificações duplicadas antes de repetir. Restrinja repasses reais a operações autorizadas.
3. Concilie lotes com extratos do provedor e saldos dos vendedores. Lance estornos e disputas pós-repasse como ajustes explícitos conforme a política. Teste compras de vários vendedores, arredondamento, falhas, eventos repetidos e disputas após liquidação. Entregue regras, mapeamento contábil, resultados da conciliação e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Divida um pedido entre dois vendedores e concilie um estorno parcial de um deles após o repasse, preservando o saldo do outro.

- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md)
- [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
