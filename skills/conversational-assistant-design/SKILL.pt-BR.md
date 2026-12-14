---
name: conversational-assistant-design
description: "Use when designing or improving a conversational assistant (chat or messaging channels) with dialogue flows, context handling, escalation to a human, and channel constraints. Use para projetar ou melhorar um assistente conversacional (chat ou canais de mensagem): fluxos de diálogo, contexto, repasse a um atendente humano e limites de cada canal."
---

# Desenho de assistentes conversacionais

Esta skill desenha a **experiência e o fluxo da conversa**. A busca com respostas citadas fica em [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md), os contratos de ferramentas em [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md), as proteções em [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) e o tutor de cursos em [ai-course-tutor-design](../ai-course-tutor-design/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o objetivo do assistente, as tarefas que ele resolve de ponta a ponta e o que está fora do escopo. Levante as perguntas reais já recebidas pelos atendentes e priorize pelas mais frequentes e pelas de maior custo.
2. Escolha os canais (site, aplicativo, mensageria, voz ou ferramentas de equipe como Slack e Teams) e as modalidades (texto, voz, imagem). Em voz, use frases curtas, confirme valores importantes em voz alta, trate erros de reconhecimento e ofereça um caminho alternativo; em entrada multimodal, diga o que foi entendido da imagem ou do áudio antes de agir; em ferramentas de equipe, restrinja comandos por permissão e registre quem pediu cada ação. Registre os limites de cada um: tamanho de mensagem, botões, mídia, janelas de resposta, identificação do usuário e requisitos de consentimento e de aviso de que se trata de um assistente automatizado.
3. Desenhe os fluxos principais com os estados da conversa: o que o assistente pergunta, o que confirma antes de agir e o que faz quando não entende. Cada fluxo precisa de saída clara: resolvido, repassado ou encerrado.
4. Defina o repasse a um humano: gatilhos (pedido do usuário, repetição de falha, assunto sensível, ação de risco), o contexto que acompanha a transferência, o comportamento fora do horário e a expectativa de espera informada ao usuário.
5. Defina a memória: o que persiste dentro da conversa e entre conversas, por quanto tempo, como o usuário vê e apaga, e como evitar misturar dados de pessoas ou de organizações.

## Parte 2 — Implementação e validação

1. Implemente os fluxos com ações confirmadas antes de efeitos irreversíveis e com o mínimo de perguntas. Responda de forma breve, no tom definido, e ofereça opções quando houver poucas alternativas.
2. Trate o inesperado: mensagem fora de escopo, ambígua, em outro idioma, com dados pessoais enviados sem necessidade, tentativas de contornar regras e silêncio do usuário. Nunca invente política, preço ou prazo; use a fonte oficial ou admita não saber.
3. Monte um conjunto de conversas de teste a partir de casos reais, com a resposta ou o desfecho esperado, e rode a cada mudança de prompt, ferramenta ou modelo, usando [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md).
4. Acompanhe taxa de resolução sem humano, de repasse, de abandono, satisfação e as perguntas sem resposta. Revise conversas por amostragem respeitando a privacidade.

## Entrega

Entregue o escopo e os canais, os fluxos com os gatilhos de repasse, a política de memória, o conjunto de conversas de teste com resultados, as métricas acompanhadas e os limites conhecidos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente de pedidos no WhatsApp, resolva consulta de status e segunda via, confirme antes de cancelar, repasse a um atendente após duas falhas ou em disputa de cobrança com o histórico resumido e teste 30 conversas reais antes de ampliar o público.

## Skills relacionadas

- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) para respostas baseadas em documentos com citação.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) para as ações que o assistente executa.
- [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) para dados pessoais, recusas e conteúdo proibido.
- [chat-bot-and-messaging-app-development](../chat-bot-and-messaging-app-development/SKILL.md) para publicar o assistente em Slack, Teams, Discord, Telegram ou WhatsApp.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) para assistentes que falam por voz, com troca de turnos e limites de latência.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
