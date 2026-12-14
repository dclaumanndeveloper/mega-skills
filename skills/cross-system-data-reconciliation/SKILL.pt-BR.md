---
name: cross-system-data-reconciliation
description: "Use when investigating inconsistent records across systems on demand or implementing recurring reconciliation, alerts, and authorized repairs. Use também para investigar registros inconsistentes entre sistemas sob demanda ou implementar conciliação recorrente, alertas e reparos autorizados."
---

# Conciliação de dados entre sistemas

Use a primeira parte para diagnóstico em leitura e planejamento. Use a segunda para implementar verificações recorrentes e preparar ou executar reparos autorizados.

## Parte 1 — Leitura, diagnóstico e planejamento

- Confirme ambientes, fontes, responsáveis, contas, chaves e campos a conciliar. Defina a fonte de verdade por campo e estado do negócio com base nos contratos existentes. Use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para rastrear origens e transformações.
- Compare registros no mesmo ponto lógico usando snapshots, checkpoints ou janelas fechadas conforme os sistemas disponíveis. Registre fuso, tolerância de atraso, cobertura de cada extração e fontes indisponíveis. Normalize formatos, moedas, precisão e estados conforme regras documentadas. Trate chaves ausentes, duplicadas ou de correspondência ambígua como evidência insuficiente para reparar.
- Classifique os resultados em consistentes, atrasos esperados, registros ausentes em recorte completo, divergências confirmadas ou casos pendentes de evidência. Informe recorte, contagens, impacto, evidências sanitizadas e ações propostas. Para um diagnóstico sob demanda, entregue o relatório sem alterar os sistemas.

## Parte 2 — Implementação, testes e reparo autorizado

- Versione regras e configure o executor persistente quando disponível. Registre checkpoints por fonte, conta e janela. Permita reprocessar a mesma janela sem duplicar achados ou alertas. Restrinja alertas a divergências persistentes conforme a política e sinalize falhas de coleta separadamente. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) para configurar o destino autorizado.
- Faça um dry run antes de reparar. Registre itens elegíveis, estado esperado e atual, operação proposta, volume máximo, critério de interrupção e recuperação. Exija autorização para aplicar no ambiente e recorte definidos. Se faltar evidência ou houver conflito entre fontes, encaminhe para revisão.
- Antes de aplicar, releia as versões dos registros. Use escrita condicional para preservar atualizações concorrentes. Prefira a operação de domínio autorizada e preserve a identidade do reparo nas tentativas conforme [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Se houver resultado indeterminado, consulte a fonte de verdade antes de repetir.
- Teste em isolamento consistência, atraso, extração incompleta, chave ambígua, divergência confirmada, alteração concorrente e repetição do reparo. Após uma execução autorizada, compare o recorte novamente, registre os efeitos e mantenha pendentes os casos ainda inconclusivos.

## Entrega

Entregue os critérios de correspondência, o relatório de diferenças por categoria, os reparos autorizados aplicados com evidência de antes e depois e as divergências que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o provedor informar um pagamento confirmado e o pedido ainda estiver pendente, compare pela referência da transação, verifique valor e moeda e aguarde a janela de atraso acordada. Se persistir a divergência, simule a atualização local. Após aprovação, aplique a transição de estado com uma chave estável, conferindo que o pedido não mudou desde o diagnóstico. O reparo da projeção local preserva a cobrança já confirmada.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
