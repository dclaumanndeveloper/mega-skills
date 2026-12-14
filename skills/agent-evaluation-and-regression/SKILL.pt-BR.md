---
name: agent-evaluation-and-regression
description: "Use when evaluating or regression-testing coding, customer support, or automation agents. Use ao avaliar agentes de programação, atendimento e automação e comparar versões."
---

# Avaliação e testes de regressão para agentes de IA

## Parte 1 — Leitura e planejamento

1. Leia os objetivos, prompts, ferramentas, contratos e avaliações existentes. Identifique modelo, versão, configuração, permissões e ambientes. Escolha tarefas representativas, incluindo casos frequentes, limites e falhas de integração.
2. Para programação, defina requisitos verificáveis em repositórios e revisões de base fixos. Para atendimento, defina respostas fundamentadas, limites de acesso e critérios de escalonamento. Para automação, defina estados finais esperados, confirmações e efeitos permitidos.
3. Para cada cenário, descreva entrada, estado inicial, resultado esperado e método de avaliação. Separe conclusão, qualidade, uso de ferramentas, custo e tempo. Defina critérios de regressão, número de repetições e tratamento de falhas de infraestrutura. Preserve casos de avaliação separados dos usados para ajustar o agente.
4. Em pedidos de diagnóstico, entregue o inventário de cobertura, as lacunas e o plano de avaliação.

## Parte 2 — Implementação e testes

1. Prepare cenários versionados com dados fictícios ou sanitizados, estado isolado por execução e integrações simuladas quando houver efeitos externos. Registre versões de modelo e ferramentas e parâmetros relevantes.
2. Em programação, valide o diff, o comportamento e os testes do projeto. Em atendimento, confira exatidão, fundamentação e encaminhamento. Em automação, confira o estado final, as confirmações e o registro dos efeitos, inclusive em falhas ou retentativas.
3. Priorize verificações determinísticas. Quando usar avaliação por modelo (LLM como juiz), prefira um juiz diferente do modelo avaliado, use critérios binários ou escalas ancoradas em exemplos, embaralhe a ordem das respostas para reduzir o viés de posição, meça a concordância com avaliadores humanos em uma amostra e recalibre quando a rubrica ou o juiz mudar. Aplique rubrica versionada e confira uma amostra com julgamento humano ou exemplos de referência. Registre discordâncias e proteja dados sensíveis nas evidências.
4. Compare referência e candidata com os mesmos casos e condições. Repita execuções, mostre variação e resultados por cenário e trate separadamente falhas de infraestrutura. No CI, use um conjunto estável para PRs e reserve avaliações mais amplas para execuções periódicas quando necessário.
5. Entregue cenários, configuração, resultados e exemplos reproduzíveis de regressão. Indique quais critérios foram atendidos e quais condições ficaram sem verificação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um agente de atendimento que passou a escalar tickets demais depois de uma troca de prompt, monte 40 conversas reais anonimizadas, rode a versão antiga e a nova três vezes cada, compare resolução correta, uso de ferramentas e custo por cenário e bloqueie o merge se a taxa de escalonamento indevido subir acima do limite definido.

## Referência e skills relacionadas

- [Anthropic Skills — Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) para o ciclo de criação de casos, avaliação e refinamento.
- [ai-context-engineering](../ai-context-engineering/SKILL.md) para selecionar trechos de código por tarefa.
- [skill-behavioral-testing](../skill-behavioral-testing/SKILL.md)
- [ai-system-improvement](../ai-system-improvement/SKILL.md) para aplicar melhorias a partir dos resultados.
- [agent-project-onboarding](../agent-project-onboarding/SKILL.md) para preparar repositórios usados por agentes de programação.
- [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) para versionar e publicar prompts.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
