---
name: electronic-invoicing-and-tax-compliance
description: "Use when designing, implementing, or reviewing electronic invoice issuance and tax calculation for sales and services, including tax rules, document signing, authority submission, cancellation and correction, and record retention. Use para projetar, implementar ou revisar a emissão de documentos fiscais eletrônicos e o cálculo de impostos: regras tributárias, assinatura, envio à autoridade, cancelamento e correção e guarda."
---

# Documentos fiscais eletrônicos e cálculo de impostos

Esta skill trata da **emissão e da conformidade fiscal** de vendas e serviços, como notas fiscais eletrônicas (por exemplo NF-e e NFS-e no Brasil) e equivalentes em outros países. O lançamento contábil fica em [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md), o checkout em [payment-checkout-integration](../payment-checkout-integration/SKILL.md), a cobrança recorrente em [subscription-billing](../subscription-billing/SKILL.md) e valores e arredondamento em [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md). Regras tributárias mudam por local e por data e não substituem o parecer de um contador ou advogado tributarista: aponte onde a validação profissional é necessária.

## Parte 1 — Leitura e planejamento

1. Identifique o que é emitido (mercadoria, serviço, ambos), por quem, para quem (empresa ou consumidor), em que municípios, estados ou países e com qual regime tributário do emissor. Mapeie o evento de negócio que dispara cada documento e quando a obrigação nasce.
2. Mapeie as regras: tributos incidentes, alíquotas, bases de cálculo, isenções, retenções e códigos de classificação de itens e de operação. Registre a origem e a data de vigência de cada regra para reproduzir um cálculo antigo.
3. Mapeie a integração: emissão direta junto à autoridade ou por um provedor, formato do documento, certificado digital do emissor, ambientes de homologação e produção, limites de uso, prazos e comportamento em contingência quando o serviço da autoridade está indisponível.
4. Defina os eventos posteriores: cancelamento, carta de correção, devolução, nota complementar e inutilização de numeração, com os prazos e as condições de cada um.
5. Defina a guarda: por quanto tempo e em que formato guardar o documento original e a prova de autorização, com acesso controlado e recuperação.

Em **modo somente leitura**, entregue o mapa de regras e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Isole as regras tributárias em dados versionados com vigência, e não em condicionais espalhadas no código, para atualizá-las sem reimplantar a aplicação e reproduzir cálculos históricos.
2. Calcule em unidades inteiras da menor fração monetária, com regra de arredondamento documentada por tributo, e compare com casos de referência do contador antes de emitir em produção.
3. Torne a emissão idempotente: um pedido gera no máximo um documento, mesmo com repetição de requisições, usando [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Guarde o estado (pendente, autorizado, rejeitado, cancelado) e trate a resposta incerta por consulta, sem emitir de novo.
4. Proteja o certificado digital e as credenciais como segredos conforme [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md), com rotação e alerta de vencimento. Valide os dados cadastrais antes do envio e exiba mensagens de rejeição compreensíveis.
5. Reconcilie periodicamente os documentos autorizados com os pedidos e os pagamentos, e alerte divergências.
6. Teste no ambiente de homologação: emissão, rejeição por dado inválido, contingência, cancelamento dentro e fora do prazo, correção, arredondamento, vários itens e tributos, e reemissão após falha de rede.

## Entrega

Entregue o mapa de regras com vigência e fonte, o fluxo de emissão e de eventos, os testes com casos de referência validados por profissional, a política de guarda, o monitoramento de rejeições e de vencimento do certificado e as questões que dependem de validação tributária.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma loja que vende produtos físicos, emita a nota ao confirmar o pagamento com chave idempotente por pedido, calcule os tributos a partir de tabelas versionadas, cubra a rejeição por cadastro inválido e guarde o documento autorizado pelo prazo legal.

## Skills relacionadas

- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) para o registro contábil das operações.
- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) para o evento de pagamento que dispara a emissão.
- [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) para guarda e descarte pelo prazo legal.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) para confirmar pagamentos Pix e boleto antes de emitir a nota.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
