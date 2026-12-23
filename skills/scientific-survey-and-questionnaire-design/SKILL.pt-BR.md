---
name: scientific-survey-and-questionnaire-design
description: "Use when designing scientific surveys, pretesting questionnaires, checking response scales, skip logic and scoring or assessing reliability. Use para criar e revisar questionários científicos, pré-testar perguntas e avaliar escalas, ramificações, pontuação e confiabilidade."
---

# Criação e avaliação de questionários científicos

Para codificar relatos e analisar temas em entrevistas, grupos focais ou respostas abertas, use [qualitative-research-and-thematic-analysis](../qualitative-research-and-thematic-analysis/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme objetivo, população, idioma, modo de aplicação, tempo disponível e uso previsto das respostas. Mapeie cada objetivo a uma dimensão, variável, pergunta e análise. Elimine coletas sem finalidade definida.
2. Verifique instrumentos existentes, licença, versão, população estudada e regras de aplicação. Documente adaptações e traduções. Não transfira automaticamente evidências de validade para outra versão ou população.
3. Escolha formatos e escalas, incluindo itens do tipo Likert quando pertinentes. Defina período de referência, âncoras e ordem das opções. Revise indução, dupla negação, perguntas com duas ideias, lacunas, sobreposição de alternativas e efeitos de ordem.
4. Confira protocolo, requisitos éticos, consentimento, acessibilidade e privacidade. Verifique coleta automática de e-mail e outros identificadores antes de prometer anonimato. Planeje entrevistas cognitivas e piloto com perfis do público, critérios de revisão e registro das mudanças.

Em **modo somente leitura**, preserve instrumentos, respostas e configurações. Grave apenas relatórios sem identificadores pessoais. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Gere questionário versionado com instruções, seções e IDs estáveis. Crie dicionário com enunciado, dimensão, tipo, opções, códigos, obrigatoriedade, condição de exibição e regra de pontuação. Diferencie salto previsto, recusa, ausência e resposta válida igual a zero.
2. Modele rotas de elegibilidade, ramificações e encerramento. Para Google Forms, Microsoft Forms ou LimeSurvey, confirme recursos e limites da versão escolhida. Prepare rascunho privado autorizado ou roteiro de configuração campo a campo quando a importação não for suportada. Exija autorização explícita para publicar ou convidar participantes.
3. Com dados sintéticos separados, teste cada rota, recusa de consentimento quando aplicável, retorno e mudança de resposta. Detecte ciclos, itens inacessíveis, campos ocultos obrigatórios e valores residuais. Confira teclado, leitor de tela e celular.
4. Implemente pontuação por dimensão conforme o manual ou protocolo. Para itens invertidos com códigos consecutivos, use mínimo + máximo − resposta somente em valores válidos. Teste extremos, pesos e mínimo de itens respondidos. Não impute ausências sem regra justificada.
5. Nas entrevistas, peça que a pessoa explique como entendeu a pergunta e escolheu a resposta. Com dados reais autorizados do piloto, examine tempo, abandono, contradições e ausências por rota usando como denominador quem recebeu o item. Preserve os dados brutos e documente revisões e novos testes.
6. Para escalas de múltiplos itens, examine dimensionalidade e pressupostos antes de estimar consistência interna por dimensão com alfa ou ômega. Informe amostra, método e incerteza. Avalie estabilidade apenas com medidas repetidas adequadas. Não declare validade com base em um coeficiente, dados sintéticos ou testes de navegação.
7. Exporte instrumento em PDF e dicionário e dados autorizados em CSV, XLSX ou JSON conforme solicitado. Reabra arquivos, confira acentos, IDs, códigos de ausência e contagens e recalcule escores de referência. Identifique etapas pendentes e limites das evidências.

## Entrega

Entregue instrumento, mapa de rotas, dicionário, regras de pontuação, plano de pré-teste e resultados disponíveis. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Se apenas usuários recentes avaliam o serviço, exclua os demais do denominador de não resposta à avaliação. Ao mudar a resposta inicial para “não usei”, confira se a nota anterior ficou fora do escore.

## Skills relacionadas

- [research-informed-consent-and-ethics](../research-informed-consent-and-ethics/SKILL.md)
- [research-preregistration-and-study-protocols](../research-preregistration-and-study-protocols/SKILL.md)
- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md)
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
