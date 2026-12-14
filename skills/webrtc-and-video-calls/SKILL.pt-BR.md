---
name: webrtc-and-video-calls
description: "Use when building or reviewing real-time audio and video calls with WebRTC, including signaling, STUN and TURN, media topology (mesh, SFU, MCU), quality adaptation, and security. Use para construir ou revisar chamadas de áudio e vídeo em tempo real com WebRTC: sinalização, STUN e TURN, topologia de mídia (malha, SFU, MCU), adaptação de qualidade e segurança."
---

# WebRTC e videochamadas

Esta skill trata do **transporte de mídia entre participantes**. Eventos de aplicação por WebSocket ou SSE ficam em [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md), a produção de transmissões ao vivo para plateias (codificador, RTMP, moderação) em [live-streaming-production](../live-streaming-production/SKILL.md) e a edição simultânea de documentos em [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o caso de uso: chamada um a um, reunião em grupo, sala com palco e plateia, atendimento ou telemedicina. Registre o número de participantes por sala, as plataformas (navegadores, aplicativos móveis, dispositivos), o uso de compartilhamento de tela e gravação e as exigências de latência.
2. Escolha a topologia pelo tamanho: conexão direta entre pares para duas pessoas, SFU (servidor que encaminha os fluxos) para grupos, e MCU (servidor que mistura) só quando o cliente não aguenta receber vários fluxos. Avalie serviço gerenciado ou servidor de código aberto antes de construir a infraestrutura de mídia.
3. Planeje a sinalização, que o WebRTC não define: troca de ofertas, respostas e candidatos ICE, controle de sala, reconexão e encerramento. Autentique e autorize cada participante no servidor e limite quem entra em cada sala.
4. Planeje a travessia de rede: STUN para descobrir o endereço público e TURN como retransmissão para redes restritivas, com credenciais temporárias, em portas e protocolos que passem por firewalls corporativos. Estime a banda do TURN, pois parte relevante das chamadas depende dele.
5. Defina a qualidade: codecs e resoluções por dispositivo, adaptação à banda (simulcast ou camadas escaláveis), cancelamento de eco e de ruído, e o comportamento quando a rede cai, como priorizar o áudio.

Em **modo somente leitura**, entregue o diagnóstico e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Implemente a sinalização com mensagens validadas e idempotentes, trate chegada de candidatos antes da resposta e reconexão sem derrubar a sala. Use o menor conjunto de servidores STUN e TURN que atenda à região dos usuários.
2. Solicite câmera e microfone apenas quando o usuário agir, explique o motivo, trate recusa, troca de dispositivo e ausência de dispositivo, e libere as trilhas ao sair para apagar o indicador do navegador.
3. Proteja a chamada: a mídia WebRTC já é criptografada em trânsito, mas autorize a sala no servidor, expire as credenciais do TURN, restrinja o TURN para não servir de proxy aberto e valide origem. Se houver gravação, informe os participantes, proteja o armazenamento e trate consentimento conforme [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md).
4. Observe a qualidade com as estatísticas da conexão: perda de pacotes, jitter, atraso, taxa de bits e tipo de candidato usado (direto ou retransmitido). Registre-as por chamada, sem conteúdo, e alerte sobre degradação.
5. Teste com condições de rede simuladas (perda, atraso, banda baixa, troca de Wi-Fi para móvel), NAT e firewall restritivos, vários navegadores e dispositivos, salas no tamanho máximo, entrada e saída repetidas e queda do servidor de mídia. Meça CPU e banda por participante.

## Entrega

Entregue a topologia escolhida com justificativa, o desenho da sinalização, a configuração de STUN e TURN, os limites de participantes testados, as métricas de qualidade acompanhadas, as decisões de segurança e privacidade e as limitações por navegador ou dispositivo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma sala de consulta online com até quatro pessoas, use um SFU gerenciado, emita credenciais TURN temporárias por sala, priorize o áudio quando a banda cair e teste a chamada em rede móvel com perda de 10% antes de liberar.

## Skills relacionadas

- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) para eventos da aplicação e sinalização por WebSocket.
- [live-streaming-production](../live-streaming-production/SKILL.md) para transmissões a grandes plateias.
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) para proteger a sinalização contra abuso.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) para fala para texto, texto para fala e agentes de voz sobre o fluxo de áudio.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
