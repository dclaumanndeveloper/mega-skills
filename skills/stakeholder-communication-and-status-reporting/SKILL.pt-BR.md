---
name: stakeholder-communication-and-status-reporting
description: "Use when communicating software project status, risks, and decisions to stakeholders: mapping audiences, writing status reports, escalating blockers, and preparing decision briefs. Use para comunicar andamento, riscos e decisões de projetos de software às partes interessadas: mapear públicos, escrever relatórios de status, escalar bloqueios e preparar pedidos de decisão."
---

# Comunicação com partes interessadas e relatórios de status

Esta skill trata de **informar e obter decisões**. O planejamento fica em [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md), a comparação técnica de alternativas em [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md), a comunicação durante incidentes em [incident-response](../incident-response/SKILL.md) e as apresentações em [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Mapeie as partes interessadas: quem decide, quem é afetado, quem precisa só saber e quem pode bloquear. Para cada uma, registre o que precisa saber, o nível de detalhe, a frequência e o canal preferido.
2. Revise a comunicação atual: relatórios que ninguém lê, surpresas de prazo, decisões que voltam, riscos descobertos tarde e informações divergentes entre canais.
3. Identifique as decisões pendentes e quem precisa tomá-las, com o prazo em que a decisão deixa de ser útil e o custo de esperar.
4. Colete os fatos antes de escrever: andamento real contra o plano, riscos com probabilidade e impacto, dependências, bloqueios e mudanças de escopo, todos com data e fonte.

Em **modo somente leitura**, entregue os achados sobre a comunicação atual no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Escreva o status com uma estrutura fixa e curta: situação geral (verde, amarelo, vermelho com critério explícito), o que foi entregue, o que vem a seguir, riscos e bloqueios com dono, decisões necessárias e mudanças desde o último relatório. Comece pela conclusão.
2. Seja específico e honesto: use números e datas, separe fato de estimativa, diga o que não se sabe e traga más notícias cedo, com um plano ou uma opção, em vez de esperar o problema crescer.
3. Para pedir uma decisão, apresente em uma página: o contexto, as opções com custo, risco e prazo de cada uma, a recomendação com o motivo e a data-limite. Registre a decisão tomada, quem a tomou e quando.
4. Escale bloqueios por um caminho combinado: primeiro o responsável, depois quem tem autoridade, com o efeito no prazo e o que se pede. Registre o resultado.
5. Adapte a mensagem ao público: executivos recebem impacto e decisão, a equipe técnica recebe detalhe e dependências, clientes recebem o que muda para eles e quando. Mantenha uma única fonte de verdade para os fatos.
6. Peça retorno periodicamente (o relatório responde às perguntas? há algo faltando ou sobrando?) e ajuste o formato e a frequência.

## Entrega

Entregue o mapa de partes interessadas, o modelo de relatório com um exemplo preenchido, o pedido de decisão em uma página, o registro de decisões e de riscos e o plano de comunicação com frequência e canais.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um projeto atrasado, publique um relatório amarelo com o critério explícito, liste o bloqueio de uma dependência com dono e data, apresente duas opções de escopo com custo e prazo e peça a decisão até sexta-feira.

## Skills relacionadas

- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para a previsão e o roadmap que sustentam o relatório.
- [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) para comparar opções técnicas em um pedido de decisão.
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md) para apresentar o status e as decisões em reuniões.
- [business-case-and-proposal-writing](../business-case-and-proposal-writing/SKILL.md) para acompanhar os benefícios prometidos nas propostas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
