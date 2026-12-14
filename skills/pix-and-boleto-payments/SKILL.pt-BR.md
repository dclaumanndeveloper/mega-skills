---
name: pix-and-boleto-payments
description: "Use when charging in Brazil with Pix or boleto: dynamic and due-date Pix charges, QR codes, boleto issuance and registration, payment webhooks, expiration, refunds, and reconciliation with bank statements and return files (e.g. receive by Pix, issue boleto, Pix webhook not arriving, payment confirmed but order unpaid, conciliação). Use para cobrar no Brasil com Pix ou boleto: cobranças Pix imediatas e com vencimento, QR Code, emissão e registro de boleto, webhooks de pagamento, expiração, devoluções e conciliação com extrato e arquivos de retorno (p. ex.: receber por Pix, emitir boleto, webhook do Pix não chega, pagamento confirmado mas pedido em aberto, conciliação)."
---

# Pagamentos com Pix e boleto

Esta skill trata de **pagamentos brasileiros em trilhos bancários que confirmam de forma assíncrona**. Use [payment-checkout-integration](../payment-checkout-integration/SKILL.md) para cartão e checkout hospedado pelo provedor, [subscription-billing](../subscription-billing/SKILL.md) para cobranças recorrentes, [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md) para contestações e [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) para documentos fiscais.

## Parte 1 — Leitura e planejamento

1. Identifique a instituição recebedora ou o provedor de pagamento, o titular da conta, os ambientes (sandbox e produção) e a documentação oficial da API Pix, do registro de boletos e dos webhooks. Trate a documentação atual do provedor e as regras do Banco Central como fonte da verdade e anote os limites do sandbox.
2. Escolha o instrumento por caso de uso. Use cobrança Pix imediata (dinâmica) no checkout, cobrança Pix com vencimento para faturas com prazo e boleto quando o pagador precisa do documento bancário ou de um prazo longo. Registre valores, prazos, multa, juros, descontos e quem pode pagar (restrição por CPF ou CNPJ do pagador, se houver).
3. Mapeie o ciclo de vida: criada, aguardando pagamento, paga, expirada, cancelada, devolvida total ou parcialmente e rejeitada. A compensação do boleto pode levar dias úteis e a confirmação do Pix é quase imediata, mas o webhook ainda pode atrasar ou se perder. Documente qual estado libera acesso ou mercadoria.
4. Liste os identificadores a guardar: o ID interno da cobrança, o ID de transação do provedor (`txid` ou equivalente), o ID fim a fim de cada pagamento Pix, o nosso número e a linha digitável do boleto e os IDs das devoluções.
5. Planeje a conciliação: webhook do provedor, API de consulta da cobrança, extrato bancário e arquivos de retorno de boletos. Indique a fonte da verdade de cada um e quem trata as divergências.

Em **modo somente leitura**, entregue os achados no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e não chame endpoints de produção.

## Parte 2 — Implementação e validação

1. Crie cada cobrança no servidor a partir de um pedido autorizado, com valor, expiração e dados do pagador definidos no servidor e uma chave de idempotência para que novas tentativas não gerem uma segunda cobrança. Exiba o QR Code e o código copia e cola (Pix) ou a linha digitável e o link do PDF (boleto), com valor e prazo.
2. Receba os webhooks por um canal autenticado conforme a documentação do provedor. Webhooks do Pix costumam ser protegidos com TLS mútuo, mas alguns provedores permitem dispensá-lo e oferecem alternativas, como um segredo na URL ou lista de IPs permitidos; confirme o que o seu provedor exige e prefira TLS mútuo quando disponível. Responda rápido, persista o evento bruto, deduplique pelo evento e pelo ID fim a fim e processe de forma assíncrona. Nunca aceite a página de retorno do navegador como prova de pagamento.
3. Antes de liberar acesso ou mercadoria, confirme valor e status conferindo o ID da cobrança e o valor, e consulte o provedor quando faltar um evento ou ele chegar fora de ordem. Trate por regra explícita pagamento após a expiração, pagamento a maior ou a menor, pagamento de pedido cancelado e pagamento duplicado.
4. Implemente devoluções (a devolução Pix referencia o ID fim a fim original) com autorização, limite no saldo devolvível, suporte a devolução parcial e registro do motivo. Planeje a devolução de boleto por transferência separada.
5. Concilie diariamente: compare cobranças do provedor, eventos de webhook, pedidos internos e extrato bancário. Reporte pago sem pedido, pedido sem pagamento, diferenças de valor e pendências mais antigas que um limite. Lance no razão conforme [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md).
6. Teste no sandbox: notificações de pagamento, expiração, duplicidade, atraso e fora de ordem, devoluções parcial e total, queda do webhook com recuperação por consulta periódica e boleto pago após o vencimento. Guarde dados pessoais e CPF ou CNPJ com retenção mínima e mascare-os nos logs.

## Entrega

Entregue o fluxo de cobrança e webhook, a máquina de estados, os identificadores guardados, as regras de devolução e expiração, o relatório de conciliação com responsáveis, a evidência de testes e a lista de verificações de produção pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma loja libera o pedido somente quando o webhook do Pix confirma o valor exato da cobrança. Se o webhook se perder, uma rotina consulta as cobranças pendentes a cada poucos minutos e a conciliação noturna compara o extrato bancário com os pedidos pagos e lista qualquer diferença para o financeiro.

## Skills relacionadas

- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) para checkout de cartão e os padrões de pagamento em comum.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para novas tentativas seguras e para conciliar o estado com um provedor externo.
- [cross-system-data-reconciliation](../cross-system-data-reconciliation/SKILL.md) para comparar registros entre sistemas.
- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) para lançar pagamentos confirmados e devoluções.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) para emitir a nota após a confirmação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
