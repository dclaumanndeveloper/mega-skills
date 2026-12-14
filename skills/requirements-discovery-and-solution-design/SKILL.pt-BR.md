---
name: requirements-discovery-and-solution-design
description: "Use when clarifying requirements, comparing designs for a new feature, or redesigning an existing workflow. Use ao descobrir requisitos e desenhar ou validar soluções."
---

# Descoberta de requisitos e desenho de soluções

## Parte 1 — Leitura e diagnóstico

1. Leia a solicitação, o código e a documentação relevante. Identifique quem usa o fluxo, qual resultado precisa alcançar e quais restrições técnicas, operacionais ou de negócio se aplicam.
2. Para funcionalidades novas, descreva a jornada e as integrações esperadas. Para redesenhos, mapeie o fluxo atual, seus consumidores, dados existentes e pontos de atrito. Registre evidências e os comportamentos que precisam ser preservados.
3. Diferencie requisitos confirmados, hipóteses e decisões em aberto. Esclareça as dúvidas que alteram o escopo ou o resultado esperado. Para pedidos somente de diagnóstico, entregue o mapa do problema e as decisões pendentes.

## Parte 2 — Desenho e validação

1. Compare abordagens viáveis quando houver uma escolha real. Avalie esforço, experiência do usuário, custo de operação e possibilidade de reversão. Em redesenhos, avalie compatibilidade, migração e coexistência de versões.
2. Registre a opção escolhida e os motivos. Descreva jornada, contratos, estados e erros relevantes. Defina critérios de aceite observáveis para fluxos principais, exceções e compatibilidade.
3. Quando uma incerteza exigir validação prática, faça um protótipo no escopo autorizado. Defina uma pergunta e um resultado esperado antes do teste. Registre o que o protótipo demonstrou e o que ficou pendente.
4. Entregue uma especificação curta com escopo, decisões, critérios de aceite e dependências. Use a especificação como entrada para a implementação quando essa etapa fizer parte do pedido.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de construir um fluxo de aprovação, entreviste quem o usa, registre requisitos e restrições, compare duas soluções com seus riscos e valide a escolhida com um protótipo ou cenário de uso.

## Referência e skills relacionadas

- [Superpowers — Brainstorming](https://github.com/obra/superpowers/tree/main/skills/brainstorming) para explorar necessidades e comparar abordagens.
- [spec-to-implementation](../spec-to-implementation/SKILL.md) para transformar a especificação em etapas verificáveis.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) para registrar decisões arquiteturais duráveis.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) para validar a solução com pessoas reais.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para planejar e priorizar a entrega depois de definir o que construir.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
