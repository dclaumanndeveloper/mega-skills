---
name: date-time-and-timezone-handling
description: "Use when code stores, converts, displays or schedules dates and times: time zones, daylight saving transitions, recurring events, calendar arithmetic, durations and date-only values (e.g. wrong time for users abroad, off by one hour after DST, recurring meeting drifts, midnight cutoff). Use para código que armazena, converte, exibe ou agenda datas e horários: fusos, horário de verão, eventos recorrentes, aritmética de calendário, durações e datas sem hora (p. ex.: horário errado para usuários no exterior, diferença de uma hora após mudança de horário, reunião recorrente que desliza, corte à meia-noite)."
---

# Datas, horas e fusos horários

## Parte 1 — Leitura e diagnóstico

1. Leia onde o sistema recebe, grava, calcula e exibe datas e horas: APIs, banco, jobs, relatórios, e-mails, front-end e integrações. Classifique cada valor: instante exato (um momento no tempo), horário de parede em um local (uma reunião às 9h em São Paulo), data sem hora (aniversário, vencimento) ou duração.
2. Identifique o fuso de cada origem e destino: servidor, banco, navegador, usuário e organização. Procure conversões implícitas, uso do relógio local do servidor, datas gravadas como texto sem fuso e comparações entre tipos diferentes.
3. Mapeie os casos de risco: transições de horário de verão (hora inexistente e hora repetida), virada de mês e de ano, anos bissextos, fusos com deslocamento fracionário, mudanças de regra de um país e eventos recorrentes que cruzam essas transições.
4. Entregue a classificação dos valores, os pontos de conversão, os defeitos reproduzidos com data e fuso e os critérios de aceite. Em pedidos de auditoria, encerre com o relatório.

## Parte 2 — Implementação e testes

1. Grave instantes em UTC com tipo próprio de data e hora com fuso. Para horário de parede futuro, como uma reunião recorrente, grave o horário local e o identificador do fuso (por exemplo, `America/Sao_Paulo`), não um deslocamento fixo. Para datas sem hora, use um tipo de data puro, sem converter por fuso.
2. Converta nas bordas: receba e devolva formatos padronizados (ISO 8601 com deslocamento), converta para o fuso do usuário ou da organização só na exibição e deixe explícito de qual fuso vem cada regra de negócio, como corte diário ou fatura mensal.
3. Faça aritmética de calendário com a biblioteca de datas da stack e não com segundos fixos. Defina como tratar a hora inexistente e a repetida, e como um evento recorrente se comporta ao cruzar a transição. Escreva durações e intervalos de forma que a regra seja inequívoca (início inclusivo, fim exclusivo).
4. Mantenha a base de dados de fusos atualizada e injete um relógio nos testes em vez de depender do relógio do sistema. Cubra fusos diferentes, as duas transições de horário de verão, virada de mês e de ano, ano bissexto, deslocamento fracionário e dados antigos gravados sem fuso.
5. Entregue as alterações, os testes com os casos de borda, a regra adotada para cada tipo de valor e o plano de correção dos dados já gravados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma reunião semanal às 9h em São Paulo vista por um usuário em Lisboa, grave 09:00 com `America/Sao_Paulo`, gere cada ocorrência no fuso de origem e converta para Lisboa só na exibição, confirmando nos testes que a hora mostrada acompanha as mudanças de horário de verão dos dois lugares.

## Skills relacionadas

- [temporal-data-modeling](../temporal-data-modeling/SKILL.md) para vigência e histórico bitemporal.
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) para agendamento de tarefas.
- [data-quality-validation](../data-quality-validation/SKILL.md) para validar datas em cargas de dados.
- [internationalization-and-localization](../internationalization-and-localization/SKILL.md) para formatos de data e hora por idioma e região.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [appointment-booking-and-availability](../appointment-booking-and-availability/SKILL.md).
