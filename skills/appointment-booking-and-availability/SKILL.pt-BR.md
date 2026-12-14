---
name: appointment-booking-and-availability
description: "Use when implementing appointment scheduling with staff or resource availability, time slots, concurrent bookings, and rescheduling. Use para implementar agendamentos com disponibilidade de pessoas e recursos, horários, reservas concorrentes e remarcação."
---

# Agendamentos e disponibilidade

## Parte 1 — Leitura e planejamento

1. Identifique serviços, durações, pessoas e recursos necessários, capacidades, horários de trabalho, exceções, intervalos de preparação e janelas de reserva. Defina o calendário oficial e o fuso de cada agenda. Use [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) para recorrência e horário de verão.
2. Defina os estados de confirmação, reserva provisória, cancelamento e expiração quando aplicáveis. Documente permissões, regras de cancelamento e remarcação e comportamento com calendários externos desatualizados ou indisponíveis. Em modo somente leitura, entregue o contrato de disponibilidade e agendamento.

## Parte 2 — Implementação e validação

1. Calcule horários pela interseção dos calendários elegíveis, excluindo reservas ativas e bloqueios e aplicando duração e intervalos de preparação. Use intervalos com início incluso e fim exclusivo e janelas de consulta limitadas. Trate a disponibilidade exibida como provisória.
2. Confira conflitos e capacidade na origem oficial antes de confirmar. Reserve todos os recursos necessários atomicamente com restrições suportadas ou atualizações serializadas. Use identificadores estáveis de solicitação e concilie resultados incertos antes de repetir.
3. Na remarcação, reserve o novo horário e libere o anterior na mesma transação quando possível. Nos demais casos, preserve a reserva original até garantir a nova e concilie transições parciais. Libere reservas canceladas ou expiradas uma única vez. Envie notificações após a confirmação das mudanças e deduplique entregas.
4. Teste concorrência pelo mesmo horário, recursos compartilhados, agendamentos consecutivos, transições de fuso, novas tentativas, calendários externos desatualizados e remarcação sem sucesso. Entregue implementação, regras, evidências e limites de capacidade ou integração ainda pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Duas pessoas solicitam o mesmo técnico e a mesma sala às 10h. Confirme apenas uma reserva e valide que uma remarcação malsucedida preserva o horário original.

Em instalação parcial, use verificações equivalentes de datas e calendários e registre as pendências.
