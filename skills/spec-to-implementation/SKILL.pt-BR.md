---
name: spec-to-implementation
description: "Use when turning a specification into an implementation for a new or existing feature. Use ao transformar requisitos de funcionalidades novas ou existentes em alterações verificáveis."
---

# Do requisito à implementação

## Parte 1 — Leitura e planejamento

1. Leia a especificação, a issue ou a conversa que define o objetivo e consulte as instruções, o código e os testes relevantes. Identifique requisitos, critérios de aceite, dependências e decisões pendentes.
2. Para funcionalidades novas, mapeie os pontos de entrada, contratos e dados necessários. Para mudanças em funcionalidades existentes, observe o fluxo atual, chamadas dependentes e dados legados. Registre quais comportamentos devem mudar e quais os consumidores precisam continuar usando.
3. Separe requisitos explícitos de hipóteses. Resolva decisões reversíveis com base nas convenções do projeto e registre a escolha. Peça esclarecimento quando uma decisão mudar substancialmente o escopo ou o comportamento esperado.
4. Divida o trabalho em etapas verificáveis. Relacione cada requisito à mudança esperada, às dependências e à verificação planejada. Para pedidos somente de planejamento, entregue o plano e os pontos que ainda exigem decisão.

## Parte 2 — Implementação e validação

1. Implemente pela interface normal do projeto, reutilizando componentes, contratos e infraestrutura existentes quando adequados. Para funcionalidades novas, valide primeiro um fluxo completo. Para mudanças, verifique os efeitos sobre consumidores e registros anteriores.
2. Trabalhe na ordem das dependências. Execute as verificações relevantes após cada mudança e mantenha atualizada a relação entre requisito, alteração e evidência. Se surgir uma divergência com a especificação, registre a decisão antes de alterar o escopo.
3. Valide os critérios de aceite no estado final. Cubra cenários de sucesso e falha que afetem o requisito. Quando houver migração, repetição de operações ou coexistência de versões, verifique a consistência e a compatibilidade pertinentes.
4. Entregue as alterações, as evidências por requisito, as decisões tomadas e as verificações pendentes. Registre o commit, o ambiente ou o artefato usado na validação quando relevante.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Dada a especificação de um filtro de pedidos, extraia os requisitos verificáveis, implemente em passos pequenos com testes para cada critério e confirme no fim que todos os requisitos estão atendidos.

## Referência e skills relacionadas

- [OpenAI Skills — Notion Spec to Implementation](https://github.com/openai/skills/tree/main/skills/.curated/notion-spec-to-implementation) para converter especificações em tarefas. Esta skill aceita fontes diferentes e acrescenta verificação de compatibilidade em mudanças.
- [delivery-verification](../delivery-verification/SKILL.md) para conferir as evidências da entrega final.
- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) para descobrir requisitos antes de especificar.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
