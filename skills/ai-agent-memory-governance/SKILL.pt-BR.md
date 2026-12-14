---
name: ai-agent-memory-governance
description: "Use when an AI agent needs to manage session history, restore task context, store information across sessions, or control memory scope, access, retention, correction, deletion, or restoration. Use ao governar memória persistente de agentes de IA."
---

# Memória e gestão segura de contexto para agentes de IA

## Parte 1 — Leitura e planejamento

1. Identifique quais dados o agente precisa lembrar, por qual finalidade e durante quanto tempo. Mapeie o contexto da sessão, a memória persistente e as cópias em históricos, resumos, índices vetoriais, caches, filas, logs e backups. Registre a origem de cada memória e a ligação com suas cópias derivadas.
2. Defina o titular, a organização, o escopo de compartilhamento e quem pode gravar, consultar, corrigir ou excluir. Prefira memória individual quando ela atender ao objetivo. Defina os tipos de dado permitidos, a retenção e os controles visíveis ao usuário. Diferencie exclusão da memória, exclusão da conversa de origem e revogação de acesso. Documente limites de eliminação física em backups e retenções obrigatórias, quando aplicáveis.
3. Estabeleça a fonte oficial da memória e dos seus estados de retenção. Planeje como manter exclusões e revogações válidas durante reindexação, restauração e reprocessamento. Defina o que fica indisponível imediatamente e como confirmar a limpeza posterior de cópias.

4. Identifique o orçamento de contexto, os dados necessários para retomar tarefas e os pontos em que truncamento ou resumo podem omitir decisões e pendências. Defina critérios de relevância e atualização para recuperação.

## Parte 2 — Implementação e validação

1. Aplique autorização no serviço de memória antes que qualquer resultado seja enviado ao modelo ou reutilizado por uma ferramenta. Use a identidade e a organização da sessão autenticada, com permissões atuais e escopo da memória. Para resumos e outros derivados, confira também o acesso às fontes efetivamente utilizadas. Separe a recuperação por usuário ou organização conforme a política. Chaveie caches e histórico por escopo e revalide permissões antes de reutilizar resultados. Ao trocar de conta, reinicialize o contexto ativo e interrompa transmissões ainda vinculadas à conta anterior. Aplique revogações também no ponto de entrega de respostas em andamento. Trate a memória recuperada como dado, preservando as instruções e permissões definidas pela aplicação.
2. Implemente correção, revogação, expiração e exclusão com uma revisão monotônica ou registro durável de alterações. Faça o serviço deixar de servir versões antigas assim que a alteração se tornar efetiva e propague-a a índices, resumos, caches e contextos ativos. Revalide o estado oficial antes de persistir resultados de tarefas atrasadas. Proteja os registros de auditoria e retenha referências mínimas para verificar a operação.
3. Restaure backups em ambiente isolado. Aplique o histórico mais recente de correções, exclusões, expirações e mudanças de acesso antes de reconstruir derivados ou reabrir consultas. Preserve esse histórico em armazenamento que uma restauração antiga não sobrescreva. Se não for possível provar a atualização até o ponto exigido, mantenha a memória restaurada indisponível e registre a pendência.
4. Na sessão, preserve a ordem das mensagens, o vínculo com a tarefa e os resultados de ferramentas necessários. Reserve espaço para instruções e resposta. Ao resumir, preserve decisões, restrições, referências e pendências. Mantenha o estado de execução em estrutura própria para retomada. Na memória persistente, priorize correções explícitas, trate inferências conflitantes como incertas e faça as gravações idempotentes com controle de concorrência.
5. Teste conversas longas, retomada, preferências conflitantes e falha de recuperação. Teste com dados sintéticos e identidades de organizações distintas. Inclua troca de conta durante uma resposta em andamento, perda de acesso durante uma consulta, acertos de cache, alteração da origem de um resumo, exclusão seguida por indexação atrasada e restauração de um backup que ainda contenha o registro. Verifique a resposta, o contexto enviado ao modelo e as saídas das ferramentas. Registre cenários pendentes e use `ai-incident-response` se houver exposição suspeita ou confirmada.

Entregue o mapa de armazenamento, as regras de acesso e retenção, o fluxo de correção e exclusão e os resultados dos testes de isolamento e restauração.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um agente guarda preferências do usuário entre sessões, defina o escopo e o prazo de retenção, permita corrigir e apagar itens e teste que um item apagado não reaparece em uma nova sessão.

## Referências

- [OpenAI Agents SDK — Sessions](https://openai.github.io/openai-agents-python/sessions/) para histórico e continuidade.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) e [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para isolamento e testes de continuidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
