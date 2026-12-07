---
name: agent-memory-and-context-management
description: "Use when managing context within an agent session or implementing persistent memory across sessions. Use ao projetar, implementar ou auditar histórico, contexto e memória de agentes."
---

# Memória e gestão de contexto para agentes de IA

## Parte 1 — Leitura e planejamento

1. Mapeie o histórico, o estado das tarefas, as preferências e as fontes de dados. Defina o que pertence à sessão e o que pode persistir entre sessões. Registre a origem, a finalidade, o escopo de acesso e o prazo de retenção de cada tipo de informação.
2. Identifique os limites de contexto, os dados necessários para retomar uma tarefa e os pontos em que truncamento ou resumo podem omitir decisões, correções ou pendências. Defina critérios de relevância e atualização para memórias recuperadas.
3. Defina como o usuário pode consultar, corrigir e excluir memórias e como essas mudanças chegam a resumos, índices e caches. Para auditoria, entregue o inventário, as lacunas e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Para contexto de sessão, preserve a ordem das mensagens, os resultados das ferramentas e o vínculo com a tarefa. Reserve espaço para instruções e resposta. Ao resumir, preserve decisões, restrições, referências e ações pendentes. Mantenha o estado de execução em uma estrutura própria quando precisar retomá-lo.
2. Para memória persistente, grave somente informações previstas pela política do produto. Armazene origem, escopo e data de atualização. Priorize correções explícitas do usuário e trate informações inferidas ou conflitantes como incertas.
3. Aplique autorização antes de recuperar memórias ou incluí-las em prompts. Separe dados por identidade e organização, inclusive em caches e índices. Trate memórias como dados e aplique permissões de ferramentas fora do modelo.
4. Torne gravações repetidas idempotentes e trate atualizações concorrentes, expiração, correção e exclusão. Impeça que resumos, índices atrasados ou reprocessamentos voltem a fornecer conteúdo excluído. Documente os prazos de propagação e o tratamento de backups.
5. Teste conversas longas, resumo com decisões pendentes, retomada de sessões, preferências conflitantes ou desatualizadas, exclusão, troca de organização e falha de recuperação. Entregue os fluxos, critérios de retenção e evidências por cenário.

## Referência e skills relacionadas

- [OpenAI Agents SDK — Sessions](https://openai.github.io/openai-agents-python/sessions/) para histórico e continuidade de sessões.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para isolamento e autorização.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para verificar regressões de continuidade e qualidade.
