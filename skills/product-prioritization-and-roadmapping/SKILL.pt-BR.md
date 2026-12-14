---
name: product-prioritization-and-roadmapping
description: "Use when deciding what to build and in what order: scoring opportunities, choosing a prioritization method (RICE, MoSCoW, value vs effort), and turning the decision into a roadmap with outcomes, assumptions and review points (e.g. too many requests and one team, which feature first, roadmap for next quarter, say no to a stakeholder). Use para decidir o que construir e em que ordem: pontuar oportunidades, escolher o método de priorização (RICE, MoSCoW, valor versus esforço) e transformar a decisão em roadmap com resultados, premissas e pontos de revisão (p. ex.: pedidos demais para um time, qual funcionalidade primeiro, roadmap do próximo trimestre, dizer não a uma parte interessada)."
---

# Priorização de produto e roadmap

## Parte 1 — Leitura e diagnóstico

1. Leia o material existente: backlog, pedidos de clientes, métricas de produto, compromissos com datas, restrições de capacidade e a estratégia declarada. Separe o que é problema de usuário, solução proposta e obrigação externa, como contrato ou norma.
2. Defina o objetivo da decisão, o horizonte e o critério de sucesso em resultados observáveis, como retenção, receita ou redução de custo. Registre quem decide e quem precisa ser consultado.
3. Para cada oportunidade, registre o problema, o público afetado, a evidência (dados, entrevistas, tickets), o esforço estimado em faixa e as dependências. Marque as premissas sem evidência e o que as validaria de forma barata.
4. Entregue o inventário das oportunidades, as premissas em aberto e os critérios de decisão propostos. Em pedidos de análise, encerre com o relatório.

## Parte 2 — Priorização e roadmap

1. Escolha um método que caiba na decisão e explique por quê: RICE (alcance, impacto, confiança, esforço) para comparar muitas oportunidades, valor versus esforço para um primeiro corte, MoSCoW para escopo de uma entrega com data fixa. Use os mesmos critérios para todas as oportunidades e registre a nota e a justificativa de cada uma.
2. Trate as notas como apoio à conversa, não como veredito. Teste a sensibilidade: o que muda se a confiança cair ou o esforço dobrar? Separe o que é obrigação (segurança, conformidade, contrato) do que é aposta e reserve capacidade para dívida técnica e imprevistos.
3. Monte o roadmap por resultados e horizontes (agora, próximo, depois), com o problema e a métrica esperada em cada item e sem prometer datas além do horizonte confiável. Registre premissas, riscos, dependências e o ponto de revisão em que cada aposta será mantida, ajustada ou encerrada.
4. Comunique a decisão com os itens que ficaram de fora e o motivo, o que mudaria a prioridade e quando haverá nova revisão. Para pedidos que não entram, registre o critério aplicado em vez de apenas recusar.
5. Entregue a lista priorizada com notas e justificativas, o roadmap, as premissas a validar e o registro da decisão. Em decisões de preço ou pacote, de experimento ou de estimativa, use as skills relacionadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para dez pedidos de funcionalidade e um time, pontue cada um com RICE usando os dados de uso, separe o pedido contratual que tem data, teste o ranking com esforço pessimista e publique um roadmap de três horizontes com a métrica esperada e a data da próxima revisão.

## Skills relacionadas

- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) para transformar feedback em evidência.
- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) para detalhar a oportunidade escolhida.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para estimar e planejar a entrega.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) para a parte do roadmap dedicada à dívida técnica.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para validar apostas antes de investir.
- [engineering-okrs-and-one-on-ones](../engineering-okrs-and-one-on-ones/SKILL.md) para transformar os resultados do roadmap em OKRs do time.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
