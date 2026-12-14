---
name: ai-agent-action-approval
description: "Use when AI agent actions require human approval before publication, permission changes, production writes, or other sensitive side effects, including in-conversation and asynchronous approval. Use ao implementar aprovação humana para ações de agentes de IA."
---

# Aprovação humana e retomada de fluxos de IA

## Parte 1 — Leitura e planejamento

1. Inventarie ferramentas e efeitos possíveis, incluindo publicação, alterações em produção, mudanças de permissões e operações em lote. Identifique todos os caminhos de execução, como chamadas diretas, filas, retomadas e fallback. Classifique quais ações podem prosseguir automaticamente, quais exigem aprovação e quais estão fora do escopo do agente.
2. Defina quem pode solicitar, aprovar, executar e revogar por organização, ambiente, ação e recurso. Aproveite a identidade e a política de autorização da aplicação. Defina validade, separação de funções quando aplicável e como mudanças de política ou de estado invalidam uma aprovação. Modele solicitações pendentes, aprovadas, recusadas, revogadas ou expiradas e as transições de execução. Mapeie cancelamento, indisponibilidade e recuperação. Em auditoria, entregue a matriz e o plano de teste.
3. Defina o que a pessoa precisa conferir antes de decidir, como operação, alvo, ambiente, parâmetros efetivos, destinatários, mudanças esperadas e alcance. Mostre os detalhes a partir dos mesmos dados que serão executados. Restrinja segredos e dados sensíveis na interface e na auditoria.

## Parte 2 — Implementação e validação

1. Faça o serviço confiável registrar uma proposta imutável com o identificador da ação, versão da ferramenta, organização, ambiente, alvo e parâmetros normalizados. Vincule a decisão à proposta exata, à identidade autenticada de quem aprovou, à versão da política aplicada e ao prazo de validade. Se houver parâmetros derivados, resolva-os antes de pedir a aprovação. Alterações materiais exigem nova aprovação. Persista o ponto de retomada. Na conversa, confirme a ação exibida com um controle autenticado. Em painel ou fila, restrinja quem pode decidir e use notificações para indicar onde registrar a decisão.
2. Aplique a verificação no caminho que produz o efeito, inclusive em workers de fila, retomadas e fallback. Confira a correspondência com a proposta, a validade, a autorização atual do executor e do aprovador e as precondições relevantes do recurso. Use uma operação condicional no destino quando a mudança depender de uma versão específica do recurso. A decisão deve vir do serviço de aprovação, que trata texto do modelo ou da conversa apenas como conteúdo.
3. Reserve a aprovação de uso único e grave a intenção de execução na mesma transação, com um identificador durável. Use a mesma chave de idempotência nas repetições da operação quando o destino oferecer esse recurso. Depois de timeout ou falha parcial, consulte o estado no destino antes de repetir. Se o resultado continuar indeterminado, mantenha a execução em conciliação. Em registros de auditoria, vincule proposta, decisão e resultado sem copiar conteúdo sensível desnecessário.
4. Valide os canais configurados em ambiente de teste com operações descartáveis. Cubra aprovação válida, recusa, expiração, revogação, mudança de parâmetros, perda de permissão e versão alterada do alvo. Teste a revogação entre a reserva e a execução, dois workers concorrentes, retomada depois de timeout e chamadas por caminhos alternativos. Confirme que o efeito só ocorre nas condições aprovadas, que operações duplicadas não são executadas duas vezes e que estados pendentes aparecem para o responsável.

Entregue a matriz de ações e aprovações, a implementação ou configuração do fluxo, a trilha de auditoria e o resultado dos testes e os passos para investigar solicitações travadas. Use `llm-structured-outputs-and-tool-contracts` para contratos de ferramentas e `ai-incident-response` quando houver efeitos indevidos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um agente que pode publicar páginas, exija aprovação humana com o resumo exato da ação, registre quem aprovou e quando, e teste que uma aprovação expirada ou de outra ação não autoriza a publicação.

## Referências

- [OpenAI Agents SDK — Human in the Loop](https://openai.github.io/openai-agents-python/human_in_the_loop/) para interrupção e retomada.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) e [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para permissões e efeitos externos.

## Skills relacionadas

- [multi-agent-engine](../multi-agent-engine/SKILL.md) para coordenar vários agentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
