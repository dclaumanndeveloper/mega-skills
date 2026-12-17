---
name: live-streaming-production
description: "Use when planning, running, or reviewing live video streams, including encoder and network setup, stream health, moderation, redundancy, accessibility, and post-stream handling. Use para planejar, executar e revisar transmissões de vídeo ao vivo: codificação e rede, saúde da transmissão, moderação, redundância, acessibilidade e pós-transmissão."
---

# Produção de transmissões ao vivo

Esta skill trata do **vídeo em tempo real**. A edição de gravações fica em `../professional-video-editing/SKILL.md`, a exportação e o controle de qualidade de arquivos em `../video-quality-control-and-export/SKILL.md` e a publicação de conteúdo pronto em `../social-content-publishing/SKILL.md`.

Para distribuir vídeos gravados com qualidade adaptativa em HLS ou MPEG-DASH, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

Para coordenar o cerimonial, o cronograma e as entradas de palco, use [event-scripting-and-stage-management](../event-scripting-and-stage-management/SKILL.md).

Para programar uma emissora de rádio com transmissão contínua, use [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md).

Para sincronizar narração esportiva, placar e replays, use [sports-broadcast-and-commentary-production](../sports-broadcast-and-commentary-production/SKILL.md).

Para tradução em tempo real com canais de interpretação simultânea, use [live-translation-and-simultaneous-interpretation](../live-translation-and-simultaneous-interpretation/SKILL.md).

Para audiodescrição ao vivo com deixas e retorno do público, use [live-audio-description-production](../live-audio-description-production/SKILL.md).

Para legendagem ao vivo no idioma original e serviços CART, use [live-captioning-and-cart-production](../live-captioning-and-cart-production/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo, o público, a plataforma de destino, a duração, a data e as exigências do evento: interatividade, bate-papo, patrocínio, conteúdo com direitos de terceiros e necessidade de gravação. Registre os responsáveis por produção, técnica, moderação e conteúdo.
2. Levante a cadeia técnica: fontes de vídeo e áudio, mesa ou software de mixagem, codificador, conexão de rede, plataforma e entrega. Verifique a largura de banda de envio disponível, com margem, as configurações de resolução, taxa de quadros e taxa de bits aceitas pela plataforma e o hardware e a energia disponíveis.
3. Avalie os riscos: queda de rede, falha do codificador, áudio ruim, direitos de música e imagens, dados pessoais exibidos em tela, comentários abusivos, vazamento de chaves de transmissão e falta de acessibilidade. Identifique o plano de contingência existente.

Em **modo somente leitura**, entregue a matriz `risco | impacto | controle | responsável` e a lista de verificação técnica e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Configure o codificador e a entrega conforme as recomendações da plataforma e a rede medida, com taxa de bits constante e com margem de segurança. Proteja a chave de transmissão como segredo, rotacione-a após o uso e restrinja quem a vê, conforme `../secrets-and-credential-management/SKILL.md`.
2. Planeje a redundância: conexão de rede secundária, segundo codificador ou envio alternativo, fonte de energia e um plano para falha de áudio, que é o que o público menos tolera. Prepare cenas de espera e de encerramento e defina quem decide a troca para o plano de contingência.
3. Cuide do áudio e da imagem: níveis, ruído e eco com ensaio, enquadramento e iluminação, e legibilidade de textos na tela. Garanta legendas ao vivo ou posteriores, descrição e alternativa acessível quando exigido, e informe quando houver conteúdo com restrições de direitos, conforme `../media-asset-and-rights-management/SKILL.md`.
4. Estruture a moderação: regras do bate-papo, moderadores com ferramentas e procedimentos para abuso, remoção de comentários e tratamento de dados pessoais. Evite exibir informações sensíveis em tela, abas e notificações.
5. Faça um ensaio completo no mesmo ambiente e na mesma rede, com a plataforma em modo de teste ou privado, e meça a estabilidade, o atraso, a qualidade do áudio e o desempenho do codificador. Durante a transmissão, monitore a saúde, a taxa de quadros descartados e o atraso e registre incidentes. Depois, revise a gravação, publique a versão final conforme `../video-quality-control-and-export/SKILL.md`, gere legendas e documente as lições.

## Entrega

Entregue o plano de produção, a configuração técnica, o plano de contingência, as regras de moderação, os resultados do ensaio e o relatório pós-transmissão. Registre cenários e plataformas ainda não testados. Transmitir em nome de terceiros ou com dados de pessoas exige autorização.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um webinar de uma hora, meça a banda de envio, configure o codificador com margem, ensaie em modo privado, mantenha uma segunda conexão para contingência, defina quem modera o bate-papo e gere as legendas da gravação depois do evento.

## Skills relacionadas

- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) para interação bidirecional em tempo real com poucos participantes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
