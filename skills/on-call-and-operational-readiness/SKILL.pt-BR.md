---
name: on-call-and-operational-readiness
description: "Use when setting up or improving on-call rotations, alert quality, escalation, handoffs, and operational readiness reviews before a service goes to production or changes owners. Use para montar ou melhorar escalas de plantão, qualidade dos alertas, escalonamento, passagem de turno e revisões de prontidão operacional antes de um serviço ir para produção ou mudar de responsável."
---

# Plantão e prontidão operacional

Esta skill trata de **quem responde, com quais meios e em que condições um serviço pode ser operado**. A resposta a um incidente em andamento fica em [incident-response](../incident-response/SKILL.md), a criação de alertas em [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md), objetivos de confiabilidade em [slo-and-error-budget](../slo-and-error-budget/SKILL.md), a revisão de uma versão específica em [release-readiness-review](../release-readiness-review/SKILL.md) e a transferência de conhecimento em [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Levante o estado atual: quem atende hoje, em que horários, por qual canal, quantos acionamentos por semana, quantos fora do expediente e quantos exigiram ação. Alertas que não pedem ação são ruído e desgastam a equipe.
2. Classifique cada alerta existente como acionável, informativo ou ruído, e verifique se tem responsável, severidade, runbook e critério de encerramento. Identifique alertas duplicados, sem dono ou que disparam por sintomas sem impacto no usuário.
3. Verifique a prontidão do serviço: objetivos de confiabilidade, painéis de saúde, logs e traces com identificador de correlação, runbooks para as falhas mais prováveis, backups testados, limites de capacidade, dependências e contatos, e a possibilidade de reverter uma mudança.
4. Avalie a sustentabilidade da escala: tamanho da rotação, cobertura de férias e feriados, compensação do plantão, tempo de descanso depois de um acionamento noturno e carga de trabalho repetitivo (toil).

Em **modo somente leitura**, entregue os achados sobre plantão e prontidão operacional no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Defina a escala com pelo menos duas pessoas por papel (titular e reserva), horários claros, regras de troca e um escalonamento com prazos: quem é chamado, em quanto tempo sem resposta passa para o próximo e quando acionar a gestão ou outras equipes.
2. Reduza o ruído: apague ou rebaixe alertas sem ação, agrupe duplicados, alerte sobre o impacto no usuário e na taxa de consumo do orçamento de erros, e não sobre cada causa possível. Todo alerta que acorda alguém precisa de runbook com verificação inicial, ação segura e critério para escalar.
3. Padronize a passagem de turno: registro curto do que está degradado, mudanças recentes, incidentes abertos, ações pendentes e riscos nas próximas horas, em um local único e pesquisável.
4. Aplique uma revisão de prontidão antes de assumir um serviço novo ou migrado, com lista de verificação por categoria (observabilidade, capacidade, segurança, recuperação, documentação e treinamento) e itens bloqueantes diferentes dos recomendados. Quem assume o plantão executa ao menos um runbook em ambiente isolado antes do primeiro turno.
5. Meça a saúde do plantão: acionamentos por turno, fora do expediente, tempo até reconhecer e resolver, proporção de alertas acionáveis, repetição das mesmas causas e satisfação da equipe. Use esses números para priorizar a eliminação de toil e as correções que removem a causa.
6. Revise a escala e os alertas a cada trimestre e depois de cada incidente grave, e feche o ciclo com as ações do pós-incidente em [incident-response](../incident-response/SKILL.md).

## Entrega

Entregue o diagnóstico de alertas (acionáveis, ruído, sem dono), a escala e o escalonamento propostos, os runbooks que faltam, o modelo de passagem de turno, a lista de prontidão com itens bloqueantes, as métricas de saúde do plantão e as ações priorizadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o plantão recebe 40 alertas por semana e 30 não exigem ação, rebaixe os 30 ao painel, vincule cada alerta restante a um runbook testado, defina escalonamento de 15 minutos e acompanhe o número de acionamentos noturnos nas próximas quatro semanas.

## Skills relacionadas

- [incident-response](../incident-response/SKILL.md) para conduzir o incidente quando o alerta dispara.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) para criar e rotear alertas acionáveis.
- [slo-and-error-budget](../slo-and-error-budget/SKILL.md) para alertar pelo consumo do orçamento de erros.
- [release-readiness-review](../release-readiness-review/SKILL.md) para a prontidão de uma versão específica.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
