---
name: payment-disputes-and-chargebacks
description: "Use when processing payment disputes and chargebacks with deadlines, evidence, and ledger reconciliation. Use para implementar ou revisar disputas e chargebacks com prazos, evidências e conciliação contábil."
---

# Disputas de pagamentos e chargebacks

## Parte 1 — Leitura e planejamento

1. Mapeie estados, motivos, prazos de resposta e registros oficiais do provedor. Identifique o pagamento original, estornos parciais, valores disputados, taxas, moedas e referências de liquidação.
2. Defina quem pode revisar evidências e decidir se aceita ou contesta. Registre prazos internos e do provedor e defina escalonamento e tratamento de casos expirados. Em modo somente leitura, entregue o mapa de estados e as lacunas operacionais.

## Parte 2 — Implementação e validação

1. Use eventos verificados do provedor e concilie com o registro oficial. Persista IDs estáveis de disputa e evento por conta, aplique transições válidas e resolva duplicatas, eventos atrasados e atualizações ausentes sem depender da ordem de chegada.
2. Monte uma fila restrita de casos com prazos, responsáveis, requisitos de evidência e auditoria. Minimize dados sensíveis e verifique o aceite das evidências pelo provedor. Exija decisão autorizada antes de enviar ou aceitar uma disputa. Concilie resultados incertos antes de repetir o envio.
3. Use [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) para registrar débitos, taxas e reversões uma única vez. Concilie com a liquidação, incluindo disputas parciais, estornos anteriores e decisões tardias. Preserve os registros existentes e lance ajustes explícitos.
4. Teste eventos duplicados e fora de ordem, prazos expirados, estornos parciais anteriores à disputa, timeout no envio e decisões favoráveis e desfavoráveis. Entregue o fluxo, os mapas de casos e lançamentos, os resultados da conciliação e as verificações pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Receba duas vezes a mesma notificação de chargeback, confirme um único débito e depois concilie a reversão quando o provedor decidir a favor do comerciante.

Em instalação parcial, use procedimentos equivalentes de escrituração e registre as pendências.
