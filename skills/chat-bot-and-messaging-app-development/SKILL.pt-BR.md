---
name: chat-bot-and-messaging-app-development
description: "Use when building or reviewing a bot or app for a chat or messaging platform such as Slack, Microsoft Teams, Discord, Telegram or WhatsApp: events and commands, request signature verification, permissions and installation, rate limits, interactive messages and reliable delivery (e.g. build a Slack bot, slash command, bot stopped receiving events, WhatsApp business integration). Use para criar ou revisar um bot ou aplicativo para uma plataforma de chat ou mensagens, como Slack, Microsoft Teams, Discord, Telegram ou WhatsApp: eventos e comandos, verificação de assinatura das requisições, permissões e instalação, limites de taxa, mensagens interativas e entrega confiável (p. ex.: criar um bot do Slack, comando com barra, bot parou de receber eventos, integração com WhatsApp Business)."
---

# Bots e aplicativos para plataformas de mensagens

## Parte 1 — Leitura e planejamento

1. Identifique a plataforma, o público (equipe interna, clientes, comunidade), os casos de uso e se o bot só responde ou também age em sistemas. Leia a documentação oficial da versão da API em uso, as políticas da plataforma e os requisitos de revisão ou aprovação do aplicativo, que podem limitar categorias de mensagens e o uso de dados.
2. Mapeie como o aplicativo recebe eventos (webhooks HTTP, conexão persistente como Socket Mode ou gateway, polling), o que precisa responder dentro de um prazo curto e o que pode ser processado depois. Liste os comandos, as mensagens interativas (botões, menus, formulários) e os eventos assinados.
3. Defina as permissões mínimas (escopos) por recurso, o modelo de instalação (um espaço de trabalho ou vários, instalação pelo administrador) e onde guardar tokens por instalação. Identifique que dados de usuários e conversas o bot lê, retém ou envia a terceiros e a base legal ou o consentimento exigido.
4. Entregue o desenho do aplicativo, as permissões, o fluxo de eventos e os critérios de aceite. Em pedidos de revisão, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Use o SDK oficial da plataforma. Verifique a assinatura e o carimbo de tempo de toda requisição recebida antes de processá-la, rejeite replays e responda ao desafio de verificação inicial. Nunca confie no conteúdo de um evento sem essa verificação.
2. Responda ao evento dentro do prazo da plataforma e processe o trabalho demorado de forma assíncrona, com fila e [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md): a plataforma reenvia eventos, então a mesma mensagem não pode gerar duas ações. Registre o identificador do evento e ignore duplicatas.
3. Armazene tokens por instalação em um cofre, conforme [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md), com rotação e revogação quando o aplicativo for desinstalado. Peça só os escopos necessários e documente por quê. Trate a desinstalação e a remoção de dados conforme a política da plataforma e a de privacidade.
4. Respeite os limites de taxa: use fila de envio com espera exponencial e a informação de limite nas respostas, agrupe mensagens quando a plataforma permitir e degrade com elegância. Em canais com janela de conversa, como o WhatsApp, use apenas os modelos de mensagem aprovados fora da janela e respeite o consentimento e o cancelamento de inscrição.
5. Projete a experiência de conversa: comandos curtos e descobríveis, ajuda, confirmação antes de ações destrutivas, mensagens de erro claras, respostas em fio quando fizer sentido e acessibilidade (texto alternativo, sem depender só de cor ou emoji). Para assistentes com IA, use [conversational-assistant-design](../conversational-assistant-design/SKILL.md) e [agent-prompt-injection-defense](../agent-prompt-injection-defense/SKILL.md), pois o texto dos usuários é entrada não confiável.
6. Teste com um espaço de trabalho ou número de teste: instalação, comandos, mensagens interativas, assinatura inválida, evento duplicado, limite de taxa, token revogado e desinstalação. Confirme os registros sem conteúdo sensível e o monitoramento de falhas e de atraso da entrega.
7. Entregue o código, a configuração do aplicativo (manifesto, escopos, URLs), as evidências dos testes, os passos de instalação e revisão da plataforma e as limitações conhecidas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um comando `/escala` no Slack, valide a assinatura da requisição, responda em menos de três segundos com uma confirmação, processe a consulta em segundo plano, publique o resultado com o `response_url`, ignore o reenvio do mesmo evento e peça apenas os escopos de comando e de leitura do canal.

## Skills relacionadas

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) para fluxos entre sistemas com ferramentas low-code.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) para o desenho da conversa e de assistentes com IA.
- [outbound-webhook-architecture](../outbound-webhook-architecture/SKILL.md) para o lado emissor de webhooks.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para tratar eventos repetidos.
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) para limites de taxa e filas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
