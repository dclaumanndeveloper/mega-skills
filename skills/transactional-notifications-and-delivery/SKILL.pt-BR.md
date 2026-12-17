---
name: transactional-notifications-and-delivery
description: "Use when designing or implementing transactional email, push notifications, and in-app notification delivery. Use ao planejar ou implementar notificações transacionais e acompanhar sua entrega."
---

# Notificações transacionais e entrega multicanal

Para preparar alertas públicos acessíveis em CAP e testar seu ciclo de vida, use [accessible-emergency-alert-production](../accessible-emergency-alert-production/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia os eventos de negócio, as filas, as integrações com provedores e as preferências dos usuários. Mapeie o evento, destinatário, canal, idioma, prazo de validade e regra de envio de cada mensagem.
2. Defina quais mensagens são essenciais e quais dependem de preferência ou permissão. Descreva o comportamento para endereço inválido, token revogado, dispositivo compartilhado e troca de conta. Defina quando um canal alternativo pode ser usado.
3. Documente os estados observáveis por canal, como pendente, aceito pelo provedor, entregue quando houver confirmação, rejeitado e lido dentro do aplicativo. Estabeleça critérios de aceite para atraso, repetição e recuperação.
4. Entregue a matriz de eventos e canais, o inventário das lacunas e o plano de implementação. Encerre esta etapa para pedidos de auditoria.

## Parte 2 — Implementação e testes

1. Reutilize as filas e os modelos existentes. Registre o evento de notificação junto à mudança de negócio quando precisarem persistir de forma atômica. Use chave estável por evento, destinatário e canal, e aplique as regras de elegibilidade antes do envio.
2. Versione templates e valide variáveis, idioma e fallback. Em e-mails HTML, use layout simples em tabelas e estilos embutidos, largura de até cerca de 600 px, texto alternativo em imagens e uma versão em texto, e teste a renderização nos principais clientes, no modo escuro e com imagens bloqueadas. Minimize dados pessoais no conteúdo, nos logs e nas prévias exibidas pelo sistema operacional. Use links de ação com escopo e validade adequados quando a mensagem autorizar uma operação.
3. Para e-mail, valide o domínio do remetente e a configuração SPF, DKIM e DMARC de acordo com o provedor. Acompanhe rejeições definitivas e reclamações. Para push, gerencie a associação do token à conta e ao dispositivo, trate expiração e remova tokens inválidos. No aplicativo, persista a notificação e proteja a consulta e a marcação de leitura por destinatário.
4. Limite retentativas a falhas recuperáveis e ao prazo de validade da mensagem. Em caso de timeout com resultado incerto, reutilize a chave do provedor quando houver suporte ou reconcilie o status antes de reenviar. Valide a autenticidade dos callbacks, deduplique eventos e preserve transições válidas diante de entregas fora de ordem.
5. Quando a aplicação também receber e-mails (respostas a notificações, criação de itens por e-mail), trate-os como entrada não confiável: valide a autenticidade do remetente e o roteamento por endereço único, limite tamanho e anexos com varredura, ignore o histórico citado, extraia o texto sem executar conteúdo ativo, deduplique pelo identificador da mensagem e responda por canal existente para evitar laços automáticos. Teste em sandbox ou com provedores simulados. Cubra confirmação, rejeição, timeout, reprocessamento, alteração de preferência antes do envio, token expirado, troca de conta e isolamento de leitura.
6. Entregue as alterações, as evidências de teste e os procedimentos para diagnosticar falhas. Acompanhe atraso das filas, falhas por canal, rejeições definitivas e entregas com estado incerto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para o e-mail de confirmação de pedido, envie por um provedor com o domínio autenticado, acompanhe rejeições e reclamações, evite duplicidades e ofereça uma notificação dentro do app como alternativa.

## Skills relacionadas

- [transactional-outbox](../transactional-outbox/SKILL.md) para persistir eventos junto a mudanças de negócio.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reenvios e confirmação de operações incertas.
- [email-domain-authentication](../email-domain-authentication/SKILL.md) para autenticar o domínio do remetente (SPF, DKIM, DMARC).
- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) para campanhas em massa de marketing.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
