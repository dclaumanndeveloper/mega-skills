---
name: complex-forms-and-multistep-flows
description: "Use when implementing branching forms with repeatable fields, saved drafts, and cross-step validation. Use para implementar formulários condicionais com campos repetíveis, rascunhos e validação entre etapas."
---

# Formulários complexos e fluxos em etapas

## Parte 1 — Leitura e planejamento

Mapeie etapas, ramificações, propriedade dos campos, regras de validação e efeitos do envio final. Defina o que persiste após recarga ou retorno, onde ficam os rascunhos, quanto duram e o que acontece quando uma resposta invalida etapas posteriores. Em modo somente leitura, entregue o fluxo e o contrato de validação sem alterar código.

## Parte 2 — Implementação e validação

1. Identifique linhas repetíveis com IDs estáveis e valide campo, etapa e relações entre etapas. Valide o envio final no servidor. Reavalie respostas posteriores quando escolhas anteriores mudarem e limpe ou retenha valores conforme regras explícitas. Direcione o foco ao resumo de erros ou ao campo relevante e preserve entradas válidas.
2. Se houver rascunho, associe-o ao titular autorizado e à versão do esquema. Revalide na retomada, trate concorrência e versões anteriores e minimize dados sensíveis armazenados. Proteja o envio final contra efeitos duplicados e concilie respostas incertas antes de repetir.
3. Teste retorno e avanço, recarga, linhas removidas, rascunho expirado, versão antiga, falha parcial e envio repetido. Entregue a implementação, as regras de rascunho e validação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um fluxo de cotação, troque entrega por retirada após preencher o endereço e confirme que os campos antigos não afetam a cotação enviada.

## Skill relacionada

- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre as pendências.
