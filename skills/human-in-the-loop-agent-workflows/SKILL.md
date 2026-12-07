---
name: human-in-the-loop-agent-workflows
description: "Use when implementing or auditing in-conversation and asynchronous human approval for AI agent actions. Use ao configurar aprovação humana e retomada de fluxos de agentes."
---

# Aprovação humana e retomada de fluxos de IA

## Parte 1 — Leitura e planejamento

1. Mapeie ferramentas e ações que produzem efeitos externos. Defina quais exigem aprovação, quem pode solicitar e decidir, qual informação o aprovador precisa ver e quando a solicitação expira.
2. Planeje a aprovação na conversa e por painel ou fila. Defina como autenticar o aprovador e vincular a decisão à ação, ao ambiente, ao destinatário e aos parâmetros exatos. Defina quando uma alteração exige nova aprovação.
3. Modele os estados de solicitação, decisão e execução. Defina o comportamento em rejeição, revogação, expiração, interrupção e resultado incerto. Em pedidos de auditoria, entregue a matriz de aprovação e o plano de validação.

## Parte 2 — Implementação e testes

1. Persista a solicitação e o ponto de retomada em armazenamento confiável. Apresente uma prévia da ação e dos efeitos. Na conversa, use um controle de confirmação que associe uma decisão autenticada à solicitação exibida. No painel ou fila, aplique as permissões do aprovador e use notificações para indicar onde a decisão deve ser registrada.
2. Vincule a decisão à versão da solicitação e grave identidade, horário e resultado da decisão. Antes de retomar, confira prazo, estado, parâmetros, permissões atuais e pré-condições relevantes. Solicite nova aprovação quando o conteúdo aprovado mudar.
3. Faça a transição para execução de forma atômica e aplique idempotência ao efeito. Se houver falha com resultado incerto, consulte o estado no destino antes de repetir. Quando o destino não permitir reconciliação, encaminhe para revisão manual. Registre a trilha de auditoria com dados sensíveis protegidos.
4. Teste ambos os canais com ações simuladas. Cubra aprovação, rejeição, expiração, revogação, mudança de parâmetros, perda de permissão, decisões concorrentes e retomada após falha. Confirme que decisões repetidas não duplicam o efeito.
5. Entregue o fluxo, a matriz de permissões, os resultados dos testes e as instruções para investigar solicitações travadas.

## Referência e skills relacionadas

- [OpenAI Agents SDK — Human in the Loop](https://openai.github.io/openai-agents-python/human_in_the_loop/) para interrupção, aprovação e retomada.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para identidade e permissões do aprovador.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para deduplicar ações e verificar resultados incertos.
