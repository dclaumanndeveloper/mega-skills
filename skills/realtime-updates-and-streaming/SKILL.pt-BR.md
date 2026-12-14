---
name: realtime-updates-and-streaming
description: "Use when designing or implementing real-time application updates with WebSocket or Server-Sent Events. Use ao planejar, implementar ou revisar fluxos em tempo real com WebSocket ou SSE."
---

# Atualizações em tempo real com WebSocket e SSE

## Parte 1 — Leitura e planejamento

1. Leia os fluxos da aplicação, as fontes de eventos, as permissões e a topologia de deploy. Identifique atualizações unidirecionais adequadas a SSE e interações bidirecionais que exigem WebSocket.
2. Defina o contrato dos eventos, a chave de ordenação, o escopo de cada canal e a política de retenção, incluindo quais eventos precisam de retomada e quais podem ser substituídos por uma nova leitura do estado.
3. Mapeie autenticação, renovação de sessão e revogação de acesso. Dimensione conexões, tamanho de mensagens, limites de buffers e comportamento para clientes lentos. Confirme o suporte do runtime, balanceador e proxy a conexões persistentes.
4. Entregue o diagnóstico, os critérios de aceite e o plano de implantação. Para pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Para SSE, envie eventos em uma resposta HTTP no formato do protocolo e configure o ambiente para entregar os dados incrementalmente. Use identificadores estáveis e aceite o último identificador recebido como cursor quando houver retenção. Verifique que o proxy não acumula a resposta antes de entregá-la.
2. Para WebSocket, autentique a abertura, valide a origem quando houver clientes de navegador e autorize cada assinatura ou operação no servidor. Valide o formato e o tamanho das mensagens. Defina como reenviar operações sem aplicar o mesmo efeito duas vezes.
3. Para ambos, limite cada conexão aos recursos autorizados. Revalide acesso durante a sessão ou invalide conexões após a revogação. Use sinais de atividade para detectar conexões interrompidas e configure encerramento e reconexão com espera progressiva e variação aleatória.
4. Quando houver retomada, coordene o cursor com o estado inicial para evitar lacunas entre a leitura e a assinatura. Deduplicate eventos por identificador e use uma leitura completa quando o cursor expirar. Compartilhe a distribuição de eventos entre instâncias quando o deploy tiver mais de uma réplica.
5. Limite buffers e defina como clientes lentos recuperam o estado após descarte ou encerramento. Teste entrega normal, desconexão, retomada, eventos repetidos ou fora de ordem, cursor expirado, troca de instância e revogação de acesso.
6. Entregue as alterações, as evidências dos testes e as métricas de conexões ativas, reconexões, atraso de entrega e eventos descartados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para notificações em tempo real, escolha SSE quando só o servidor envia, trate reconexão com o último identificador recebido, limite as conexões por usuário e teste a queda de rede.

## Skills relacionadas

- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) para limitação e controle de sobrecarga.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reenvios e recuperação de estado.
- [game-development](../game-development/SKILL.md) para jogos com multiplayer e tempo real.
- [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) para a semântica de edição simultânea sobre este transporte.
- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) para chamadas de áudio e vídeo entre participantes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
