---
name: adaptive-video-streaming-and-vod
description: "Use when building adaptive bitrate video on demand (VOD), transcoding renditions, packaging HLS or MPEG-DASH with CMAF and testing player quality switches. Use para distribuir vídeo sob demanda com streaming adaptativo, definir taxas de bits e testar reprodução, troca de qualidade e pausas por falta de dados."
---

# Streaming adaptativo e vídeo sob demanda

## Parte 1 — Análise e planejamento

1. Identifique o máster aprovado, dispositivos, redes, idiomas, requisitos de acesso e metas de reprodução. Use ffprobe para conferir duração, resolução, proporção, cadência, cor e faixas. Inspecione cenas estáticas, texto e movimento rápido para identificar limites da fonte.
2. Monte a matriz `dispositivo | protocolo | codec | resolução | bitrate médio e de pico | áudio | DRM`. Compare H.264, H.265, VP9 e AV1 conforme suporte de decodificação, contêiner e custo. Inclua uma opção compatível para aparelhos antigos.
3. Selecione níveis entre 144p e 4K conforme a resolução útil e a rede. Preserve a proporção e evite ampliar a fonte. Compare trechos representativos em cada nível e descarte variantes que aumentam o custo sem ganho visual perceptível.
4. Estime armazenamento em bytes multiplicando a duração em segundos pela soma das taxas médias em bits/s e dividindo por oito. Conte faixas compartilhadas uma vez. Para tráfego, use o tempo assistido e a taxa média efetivamente selecionada, incluindo áudio. Estime horas de processamento pela velocidade medida por variante e informe as premissas.

Em **modo somente leitura**, grave apenas relatórios. Não transcodifique, publique ou altere infraestrutura. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Automatize o FFmpeg com a matriz aprovada em diretório versionado. Preserve os originais. Alinhe os quadros de acesso aleatório nas mesmas fronteiras de segmento entre variantes e use grupos de imagens fechados. Verifique os tempos reais, inclusive em taxas fracionárias.
2. Gere playlists HLS de vídeo sob demanda e manifesto MPEG-DASH estático conforme os destinos. Compartilhe segmentos CMAF apenas quando codecs, temporização e criptografia forem compatíveis. Confira arquivos de inicialização, referências, durações, taxas anunciadas e término do último segmento.
3. Associe áudios alternativos e legendas por idioma, função e seleção padrão. Se houver DRM, configure o empacotador e o servidor de licenças autorizado conforme o dispositivo. Proteja chaves e tokens, teste sessões válidas e expiradas e registre dependências indisponíveis.
4. Configure armazenamento de objetos e CDN com HTTPS, tipos MIME, CORS, requisições por intervalo e cache coerente com o controle de acesso. Em publicação autorizada, envie segmentos antes dos manifestos e preserve a versão anterior para reversão.
5. Integre HLS nativo, hls.js, Shaka Player ou Video.js conforme o suporte real. Habilite seleção automática por vazão e reserva de reprodução. Teste redes lentas, queda e recuperação de banda, avanço, retomada, troca de idioma e sincronismo nas mudanças de qualidade.
6. Monitore tempo até o primeiro quadro, falhas de início, mudanças de qualidade e duração das interrupções. Calcule a fração de interrupção sobre reprodução mais interrupções, excluindo início, buscas e pausas voluntárias. Compare com as metas por dispositivo e rede sem registrar credenciais.

## Entrega

Entregue configurações reproduzíveis, manifestos e segmentos solicitados, matriz de compatibilidade e relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, custos, métricas, evidências, severidade, ações e limites. Confira ambos os arquivos e indique testes, publicação ou geração pendentes.

### Exemplo

Para uma aula em 1080p, simule queda de banda e recuperação. Confirme que o player reduz a qualidade sem perder a posição, mantém as legendas sincronizadas e volta a um nível superior quando a rede estabiliza.

## Skills relacionadas

- [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
