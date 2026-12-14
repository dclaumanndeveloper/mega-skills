---
name: financial-ledger-and-audit-trail
description: "Use when reviewing or implementing a double-entry financial ledger for payments, partial refunds, fees, settlements, or internal wallets and balances. Use também para revisar ou implementar um livro-razão de partidas dobradas para pagamentos, estornos parciais, taxas, liquidações ou carteiras e saldos internos."
---

# Ledger financeiro e trilha de auditoria

Use a Parte 1 para diagnosticar e planejar em leitura. Use a Parte 2 quando o pedido incluir implementação e testes. Confirme as regras de contabilização com o responsável financeiro.

## Parte 1 — Leitura e planejamento

- Mapeie fontes, contas, moedas, responsáveis e estados de autorização, captura, estorno, liquidação e transferência. Separe valores pendentes, disponíveis e contabilizados. Identifique quando cada operação produz um lançamento e qual fonte comprova o movimento.
- Modele partidas dobradas para cobranças, estornos totais e parciais, taxas, repasses, créditos, débitos e transferências entre carteiras. Defina direção, precisão, arredondamento e invariantes por moeda. Para câmbio, modele as contrapartidas de cada moeda e registre taxa e arredondamento.
- Revise o fechamento dos saldos, as referências ao provedor e os riscos de duplicação ou concorrência. Entregue matriz de operações e lançamentos esperados, regras de saldo, critérios de conciliação e pendências.

## Parte 2 — Implementação e testes

- Grave o conjunto completo de débitos e créditos em uma única transação e verifique o equilíbrio por moeda antes da confirmação. Use unidades monetárias inteiras conforme o expoente da moeda ou decimais exatos conforme o contrato. Preserve o histórico de lançamentos confirmados e faça ajustes com novas partidas vinculadas ao lançamento original.
- Use identidade estável e unicidade por operação lógica. Trate notificações repetidas e fora de ordem. Para estornos parciais, valide atomicamente o valor acumulado contra o total elegível, incluindo concorrência. Distinga a solicitação de estorno de sua confirmação pelo provedor.
- Para carteiras, calcule saldo a partir do ledger ou de uma projeção reconciliável. Aplique limites de saldo e reservas na mesma fronteira transacional que autoriza a movimentação. Teste débitos concorrentes e evite liberar ou consumir duas vezes a mesma reserva.
- Registre quem ou qual serviço iniciou a operação, quando ocorreu e quando foi contabilizada, as referências de origem, as relações entre lançamentos e as aprovações de ajustes manuais. Restrinja acesso e mantenha segredos e dados de pagamento desnecessários fora do ledger e dos logs.
- Concilie movimentos e saldos com extratos e registros internos por conta, moeda e período. Considere atraso de liquidação, taxas e diferença entre valores brutos e líquidos. Use [cross-system-data-reconciliation](../cross-system-data-reconciliation/SKILL.md) para investigar divergências e [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para repetir operações com segurança.
- Em teste ou sandbox, verifique equilíbrio, duplicatas, concorrência, estornos parciais, taxas, transferências, reconstrução de saldos e conciliação. Entregue desenho, código, migrations, evidências e pendências. Movimentações reais e ajustes em produção dependem de autorização para o ambiente e a operação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Após confirmar um estorno parcial, registre um novo lançamento vinculado à captura original. Uma reentrega deve produzir o mesmo resultado sem duplicar a movimentação. Confira o saldo reconstruído e concilie o estorno com o extrato do provedor.

## Skills relacionadas

- [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md) para representar valores e converter moedas.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) para documentos fiscais e cálculo de impostos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [marketplace-seller-payouts](../marketplace-seller-payouts/SKILL.md).
