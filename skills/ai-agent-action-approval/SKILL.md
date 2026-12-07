---
name: ai-agent-action-approval
description: "Use when AI agent actions require human approval before publication, permission changes, production writes, or other sensitive side effects. Use ao implementar aprovação humana para ações de agentes de IA."
---

# Aprovação humana para ações de agentes de IA

## Parte 1 — Leitura e planejamento

1. Inventarie ferramentas e efeitos possíveis, incluindo publicação, alterações em produção, mudanças de permissões e operações em lote. Identifique todos os caminhos de execução, como chamadas diretas, filas, retomadas e fallback. Classifique quais ações podem prosseguir automaticamente, quais exigem aprovação e quais estão fora do escopo do agente.
2. Defina quem pode solicitar, aprovar, executar e revogar por organização, ambiente, ação e recurso. Aproveite a identidade e a política de autorização da aplicação. Defina validade, separação de funções quando aplicável e como mudanças de política ou de estado invalidam uma aprovação. Mapeie cancelamento, indisponibilidade do serviço e recuperação.
3. Defina o que a pessoa precisa conferir antes de decidir, como operação, alvo, ambiente, parâmetros efetivos, destinatários, mudanças esperadas e alcance. Mostre os detalhes a partir dos mesmos dados que serão executados. Restrinja segredos e dados sensíveis na interface e na auditoria.

## Parte 2 — Implementação e validação

1. Faça o serviço confiável registrar uma proposta imutável com o identificador da ação, versão da ferramenta, organização, ambiente, alvo e parâmetros normalizados. Vincule a decisão à proposta exata, à identidade autenticada de quem aprovou, à versão da política aplicada e ao prazo de validade. Se houver parâmetros derivados, resolva-os antes de pedir a aprovação. Alterações materiais exigem nova aprovação.
2. Aplique a verificação no caminho que produz o efeito, inclusive em workers de fila, retomadas e fallback. Confira a correspondência com a proposta, a validade, a autorização atual do executor e do aprovador e as precondições relevantes do recurso. Use uma operação condicional no destino quando a mudança depender de uma versão específica do recurso. A decisão deve vir do serviço de aprovação, que trata texto do modelo ou da conversa apenas como conteúdo.
3. Reserve a aprovação de uso único e grave a intenção de execução na mesma transação, com um identificador durável. Use a mesma chave de idempotência nas repetições da operação quando o destino oferecer esse recurso. Depois de timeout ou falha parcial, consulte o estado no destino antes de repetir. Se o resultado continuar indeterminado, mantenha a execução em conciliação. Em registros de auditoria, vincule proposta, decisão e resultado sem copiar conteúdo sensível desnecessário.
4. Valide em ambiente de teste com operações descartáveis. Cubra aprovação válida, recusa, expiração, revogação, mudança de parâmetros, perda de permissão e versão alterada do alvo. Teste a revogação entre a reserva e a execução, dois workers concorrentes, retomada depois de timeout e chamadas por caminhos alternativos. Confirme que o efeito só ocorre nas condições aprovadas, que operações duplicadas não são executadas duas vezes e que estados pendentes aparecem para o responsável.

Entregue a matriz de ações e aprovações, a implementação ou configuração do fluxo, a trilha de auditoria e o resultado dos testes. Use `llm-structured-outputs-and-tool-contracts` para contratos de ferramentas e `ai-incident-response` quando houver efeitos indevidos.
