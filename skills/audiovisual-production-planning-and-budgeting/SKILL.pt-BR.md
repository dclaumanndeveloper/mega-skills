---
name: audiovisual-production-planning-and-budgeting
description: "Use when breaking down scripts into production budgets, shooting schedules and call sheets, tracking actuals or estimating AI animation and post-production costs. Use para decupar roteiros, orçar produções audiovisuais, planejar diárias, gerar ordens do dia e comparar despesas realizadas com o orçamento aprovado."
---

# Planejamento e orçamento de produções audiovisuais

Para registrar tomadas e conferir a continuidade do roteiro entre diárias, use [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme versão do roteiro, entregas, prazo, teto de gastos, moeda, região e recursos disponíveis. Identifique quem aprova custos e mudanças. Registre a origem, a data e a validade de cada cotação. Sinalize preços desconhecidos como pendentes e indique quais totais estão incompletos.
2. Decupe o roteiro em `ID da cena | duração em tela | trabalho estimado | locação | elenco e equipe | equipamentos | arte | pós-produção | dependências`. Mantenha IDs estáveis entre revisões. Diferencie minutos de vídeo, horas de trabalho e diárias faturáveis.
3. Levante custos de preparação, gravação, deslocamento, licenças, edição, som, revisão e entrega. Para IA, estime unidades faturáveis por tentativa e tentativas por plano aprovado. Para renderização e armazenamento, estime horas de GPU e GB-mês. Desconte franquias incluídas uma única vez.
4. Compare cenários econômico, intermediário e profissional com as mesmas entregas de referência. Explicite mudanças de escopo, qualidade, prazo e risco. Separe impostos, câmbio e reserva de contingência, indicando a base de cálculo de cada um.
5. Agrupe cenas por locação e disponibilidade. Considere luz natural, montagem, transporte, pausas, desmontagem e limites de jornada aplicáveis. Registre riscos, responsáveis, alternativas e folgas para clima, indisponibilidade e novas renderizações.

Em **modo somente leitura**, preserve planilhas e agendas e grave apenas os relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Gere uma planilha XLSX com abas de premissas, cenas, custos, cronograma, despesas e resumo. Vincule registros por ID. Calcule cada item por quantidade × preço unitário. Lance custos compartilhados uma vez e confira se os rateios somam 100%. Separe entradas editáveis das fórmulas.
2. Monte o cronograma com início, fim, responsável e predecessores por tarefa. Verifique conflitos de equipe e equipamento. Gere uma ordem do dia por diária com horários de apresentação, cenas, local, recursos, pausas, deslocamentos e plano alternativo. Para animação, organize lotes de planos e filas de renderização.
3. Preserve a versão aprovada do orçamento. Vincule despesas a comprovantes e reduza o saldo de cada compromisso conforme o gasto for reconhecido. Calcule a previsão final somando realizado, compromissos em aberto e trabalho restante ainda sem compromisso. Desvio = previsão final − orçamento aprovado. Destaque estouros e explique as causas.
4. A cada revisão, compare cenas incluídas, alteradas ou removidas. Recalcule diárias, custos e tarefas dependentes, mantendo gastos realizados e multas de cancelamento. Quantifique economias possíveis com agrupamento de locações ou reaproveitamento de recursos. Apresente o impacto antes de alterar a versão aprovada.
5. Recalcule e reabra a planilha. Confira referências, subtotais, moeda, duplicidades, cobertura das cenas e coerência entre ordens do dia e cronograma. Em cópia, varie uma quantidade e confira o efeito no total. Registre verificações indisponíveis. Não contrate, reserve, pague ou envie convocações sem autorização específica.

## Entrega

Entregue o XLSX, cronograma, ordens do dia aplicáveis e relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, cenários, premissas, evidências, severidade, ações e limites. Confira a legibilidade das tabelas e os totais entre formatos. Informe falhas de geração.

### Exemplo

Duas cenas compartilham uma diária de estúdio. Ao remover uma delas, mantenha a diária se a outra ainda exigir a reserva. Recalcule apenas os itens dispensáveis e registre a economia líquida.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [documentary-production](../documentary-production/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
