---
name: usability-testing-and-ux-research
description: "Use when planning and running usability tests or user research on an interface, then turning the observations into prioritized, verifiable fixes (e.g. user interviews, why users drop off, is the interface easy to use, observation sessions). Use para planejar e conduzir testes de usabilidade e pesquisa com usuários e transformar as observações em correções priorizadas e verificáveis (p. ex.: entrevistas com usuários, por que abandonam o fluxo, a interface é fácil de usar, sessões de observação)."
---

# Testes de usabilidade e pesquisa com usuários

Esta skill valida **uma interface ou fluxo com pessoas reais**. O levantamento de requisitos antes da construção fica em [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md), as barreiras de acessibilidade em [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) e as métricas de uso em produção em [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina a decisão que o estudo apoia e as perguntas a responder, como "o usuário encontra a opção de cancelar?". Identifique o público, os cenários e as tarefas reais, sem pistas no enunciado que revelem a resposta.
2. Escolha o método pelo que se quer saber: teste moderado para entender o porquê, não moderado para medir tempo e sucesso em escala, entrevista para contexto, teste de cinco segundos para primeira impressão. Prefira poucas pessoas por rodada, de 5 a 8 por perfil, e repita após as correções.
3. Defina as medidas antes de começar: taxa de conclusão por tarefa, tempo, erros, caminhos alternativos e uma pergunta de satisfação padronizada. Recrute por critério de comportamento, não só demográfico, e inclua pessoas que usam tecnologia assistiva.
4. Obtenha consentimento para gravar e minimize dados pessoais. Use [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) quando houver dados de menores ou sensíveis.

## Parte 2 — Condução, análise e correção

1. Faça um piloto para ajustar tarefas ambíguas. Conduza sem ajudar, peça que a pessoa pense em voz alta e registre o que ela faz, não só o que diz.
2. Registre cada problema com a tarefa, a evidência (trecho gravado ou citação), quantos participantes o encontraram e a gravidade: bloqueia a tarefa, causa atraso ou erro recuperável, ou é incômodo.
3. Priorize por gravidade e frequência e proponha uma correção por problema, com o critério para considerá-lo resolvido. Separe achados de opinião: um pedido de usuário só vira requisito com evidência de necessidade.
4. Implemente as correções de maior impacto e repita a mesma tarefa com novos participantes. Compare conclusão e erros com a rodada anterior.

## Entrega

Entregue o plano e o roteiro usados, o resumo por tarefa com as medidas, a lista priorizada de problemas com evidência, as correções feitas, o resultado do reteste e os limites do estudo, como amostra pequena.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um fluxo de cadastro com abandono alto, teste cinco pessoas na tarefa "crie uma conta e confirme o e-mail", registre que quatro não encontram o reenvio do código, mova a ação para junto do campo, e reteste com outras cinco para confirmar a queda de erros.

## Skills relacionadas

- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) para decidir o que construir antes de testar.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para barreiras de acessibilidade identificadas nos testes.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) para medir em produção o efeito das correções.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) para ouvir clientes em escala além dos testes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
