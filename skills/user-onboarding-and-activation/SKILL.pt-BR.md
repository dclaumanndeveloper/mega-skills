---
name: user-onboarding-and-activation
description: "Use when designing or improving the first-use experience of a product: defining the activation milestone, onboarding steps, empty states, checklists, lifecycle messages and the metrics that show whether new users reach value (e.g. users sign up and never come back, drop-off after signup, first-run tutorial, activation rate). Use para projetar ou melhorar a primeira experiência de uso de um produto: marco de ativação, etapas de integração, estados vazios, listas de tarefas, mensagens de ciclo de vida e as métricas que mostram se novos usuários chegam ao valor (p. ex.: usuários se cadastram e não voltam, abandono após o cadastro, tutorial do primeiro acesso, taxa de ativação)."
---

# Integração e ativação de usuários

## Parte 1 — Leitura e diagnóstico

1. Leia o fluxo atual do cadastro até o primeiro valor: telas, e-mails, estados vazios, permissões pedidas e eventos já medidos. Identifique os tipos de usuário e o que cada um quer realizar primeiro.
2. Defina o marco de ativação como uma ação observável que se correlaciona com retenção, como criar o primeiro projeto ou convidar um colega, e justifique a escolha com dados ou com a hipótese a validar. Meça o tempo até o marco.
3. Monte o funil do cadastro à ativação com a taxa e o tempo de cada etapa, por origem e por tipo de usuário. Localize onde as pessoas abandonam e investigue a causa com sessões gravadas, tickets e entrevistas antes de propor soluções.
4. Entregue o marco proposto, o funil medido, as hipóteses de abandono ordenadas e as correções candidatas. Em pedidos de diagnóstico, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Reduza o caminho até o valor: peça só o que é necessário agora, adie configurações e convites, preencha o que for possível com padrões e dados importados e ofereça um exemplo funcional. Use estados vazios que expliquem o próximo passo, e listas de tarefas curtas ligadas ao marco de ativação.
2. Adapte o fluxo ao tipo de usuário e ao contexto, sem forçar um tutorial único. Torne qualquer guia ou dica dispensável, retomável e acessível por teclado e leitor de tela. Mantenha o consentimento e as preferências de comunicação respeitados.
3. Desenhe as mensagens de ciclo de vida (boas-vindas, lembrete de etapa pendente, celebração do marco) acionadas por eventos e não só por tempo, com limite de frequência, saída fácil e conteúdo que leve à próxima ação. Use [transactional-notifications-and-delivery](../transactional-notifications-and-delivery/SKILL.md) para o envio.
4. Instrumente as etapas e o marco com eventos nomeados e consistentes e defina as métricas de proteção, como reclamações, cancelamentos e tickets de suporte. Valide a mudança com um experimento quando houver tráfego suficiente e, caso contrário, compare coortes com cautela e registre as limitações.
5. Entregue as alterações, o marco e as métricas definidas, o resultado do teste e o plano de acompanhamento. Registre o que foi adiado e as hipóteses ainda sem evidência.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se metade dos cadastros não cria o primeiro projeto, defina esse evento como ativação, ofereça um projeto de exemplo no estado vazio, envie um lembrete só a quem não concluiu a etapa em dois dias e compare a taxa de ativação com um grupo de controle.

## Skills relacionadas

- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) para os eventos e as métricas do funil.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para validar as mudanças.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) para a etapa anterior ao cadastro.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para guias e fluxos acessíveis.
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) para consentimento e preferências de comunicação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
