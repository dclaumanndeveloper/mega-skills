---
name: video-quality-control-and-export
description: "Use when inspecting or exporting vertical and horizontal videos for social platforms or other delivery targets. Use ao revisar qualidade e exportar vídeos verticais e horizontais."
---

# Controle de qualidade e exportação de vídeos

Para masterizar ou verificar um pacote DCP para projeção em cinema, use [digital-cinema-mastering-and-dcp](../digital-cinema-mastering-and-dcp/SKILL.md).

Para entregar filmes e séries em pacotes IMF a distribuidoras de streaming, use [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md).

Para distribuir vídeos gravados com qualidade adaptativa em HLS ou MPEG-DASH, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

Para coordenar comentários por cena e aprovação de cortes pelo cliente, use [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md).

Para reconstruir o corte aprovado com originais de câmera antes da finalização, use [video-conforming-and-online-finishing](../video-conforming-and-online-finishing/SKILL.md).

Para avaliar e reduzir riscos de flashes e efeitos estroboscópicos, use [photosensitive-content-safety-audit](../photosensitive-content-safety-audit/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Identifique o mestre, a linha do tempo e os destinos. Confira nas especificações atuais de cada canal proporção, resolução, taxa de quadros, codec, áudio e formatos de legenda. Registre as configurações aprovadas para cada entrega.
2. Inspecione o arquivo com ffprobe ou ferramenta equivalente. Confira duração, resolução, proporção, rotação, taxa de quadros, espaço de cor e trilhas. Reproduza em velocidade normal e examine cenas com movimento, detalhes finos e cortes na escala de entrega.
3. Registre problemas com marcação de tempo, incluindo pixelização, quadros congelados não previstos, cortes, legendas ilegíveis e desvios de sincronismo. Compare com o mestre para localizar a origem. Em pedidos de revisão, entregue os achados e as correções propostas.

## Parte 2 — Exportação e validação

1. Use o melhor mestre disponível. Corrija defeitos na origem ou na linha do tempo quando necessário. Evite recompressões sucessivas e só mude a taxa de quadros, a resolução ou o espaço de cor quando o destino ou a correção exigir.
2. Para vídeos verticais de Shorts, Reels e TikTok, confira enquadramento, posição do assunto e áreas que a interface pode cobrir. Para versões horizontais de YouTube e outras entregas, valide a composição e a legibilidade na resolução de destino. Revise o reenquadramento plano a plano quando converter entre formatos.
3. Exporte com parâmetros documentados por destino. Valide trilhas de áudio, picos, inteligibilidade e sincronismo, além de legendas incorporadas ou separadas conforme o pedido. Confira as marcações de tempo após cortes ou conversões.
4. Inspecione e reproduza cada arquivo exportado. Confira o início, o meio, o fim e os trechos com falhas anteriores. Para animações, verifique se o movimento previsto aparece nas cenas. Se houver uma prévia autorizada na plataforma, compare a reprodução após o processamento e registre as diferenças.
5. Entregue os arquivos por destino, os parâmetros de exportação e o resultado das verificações. Registre defeitos da fonte e verificações que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de exportar um vídeo para redes sociais, confira o áudio, a legibilidade em tela pequena e as margens seguras, exporte nas proporções vertical e horizontal e verifique o arquivo final no aparelho.

Se a degradação persistir no melhor original disponível e não for possível renderizar a cena novamente, use [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md).

## Skills relacionadas

- [professional-video-editing](../professional-video-editing/SKILL.md) para corrigir problemas na montagem.
- [narrated-animated-video](../narrated-animated-video/SKILL.md) para revisar movimentos e cenas da animação.
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md) para revisar versões de áudio e legendas por idioma.
- [live-streaming-production](../live-streaming-production/SKILL.md) para conduzir transmissões ao vivo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
