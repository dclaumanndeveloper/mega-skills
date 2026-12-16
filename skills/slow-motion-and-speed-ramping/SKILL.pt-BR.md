---
name: slow-motion-and-speed-ramping
description: "Use when planning high frame rate capture, cinematic slow motion, super slow motion or speed ramps synchronized to impacts and beats. Use para planejar gravações em alta taxa de quadros, câmera lenta e super lenta, rampas de velocidade e sincronização de impactos com batidas musicais."
---

# Câmera lenta e rampas de velocidade

## Parte 1 — Análise e planejamento

1. Confirme o movimento a destacar, a duração desejada e a taxa de saída F. Consulte os tempos de apresentação com ffprobe. Compare a taxa de captura C com a de reprodução do arquivo e verifique se a câmera já aplicou câmera lenta. Identifique taxa variável, duplicatas, cortes e desfoque.
2. Para velocidade v em relação ao tempo real (1 = normal), planeje C ≥ F/v para obter uma amostra real por quadro sem repetição em captura uniforme. Avalie 60, 120, 240 fps ou mais conforme resolução, luz e limite de gravação. Se C for incerta, registre a limitação.
3. Em nova captura, teste obturador de 180° (exposição de 1/(2C) segundo), ajuste luz e abertura e confira cintilação, ruído e nitidez do movimento. Reserve imagens antes e depois da ação para as transições.
4. Marque início, impacto, recuperação e batidas em `tempo na fonte | tempo na saída | velocidade | transição | áudio`. Fixe o instante do impacto na saída. Para velocidade constante, divida a duração real por v. Para rampas, integre a velocidade sobre o tempo de saída e confira se há material suficiente.

Em **modo somente leitura**, entregue o mapa e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Preserve os originais e não renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em uma cópia. Para trechos uniformes em tempo real, use FFmpeg com `setpts=(PTS-STARTPTS)/v,fps=F`, substituindo v e F pelos valores numéricos. Se o arquivo já estiver desacelerado, use a razão entre a velocidade desejada e a atual no divisor.
2. Para rampas, crie pontos de velocidade no DaVinci Resolve e suavize a entrada e a saída na curva de velocidade. Confira o impacto após cada ajuste. Sem Resolve, use o mapa para selecionar por tempo os quadros de origem de cada quadro de saída.
3. Priorize quadros reais. Se faltarem amostras, compare o trecho com e sem interpolação por RIFE antes de reamostrar na taxa final. Separe cortes e verifique oclusões, dedos, partículas e contornos. Se surgirem deformações, reduza a desaceleração ou mantenha a cadência original e documente a decisão.
4. Use fluxo óptico do OpenCV para localizar descontinuidades de movimento. Aplique desfoque direcional apenas onde melhorar a fluidez e preserve o detalhe do impacto. Inspecione rastros e bordas duplas.
5. Mantenha a música na duração original, reposicione efeitos no contato e trate a fala separadamente, preservando o tom quando solicitado. Verifique a sincronia no início, no impacto e no fim.
6. Decodifique o vídeo exportado. Compare duração, taxa, contagem e tempos dos eventos com o mapa. Revise cada transição quadro a quadro e em velocidade normal para identificar saltos, repetições e artefatos.

## Entrega

Entregue o mapa de velocidades, o vídeo ou projeto solicitado, os parâmetros de captura e exportação e a lista de trechos com quadros sintéticos. Registre ferramentas indisponíveis e verificações pendentes.

### Exemplo

Um segundo gravado a 120 fps e reproduzido a 24 fps com um quadro de saída por foto dura cinco segundos a 20% da velocidade real.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md)
- [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
