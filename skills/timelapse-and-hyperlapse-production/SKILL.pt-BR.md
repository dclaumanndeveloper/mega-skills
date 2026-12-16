---
name: timelapse-and-hyperlapse-production
description: "Use when planning time-lapse intervalometer capture, stabilizing moving hyperlapse paths or processing day-to-night photo sequences and accelerated footage. Use para calcular intervalos de captura em time-lapse, estabilizar trajetórias de hyperlapse e tratar cintilação e transições entre dia e noite em fotos ou vídeos acelerados."
---

# Produção de time-lapse e hyperlapse

Para câmera lenta e rampas de velocidade sincronizadas com impactos, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique a origem (nova captura, fotos ou vídeo), o evento, a duração real T em segundos, a duração final D, a taxa F em fps e a resolução. Escolha câmera fixa para time-lapse ou percurso com referência visual estável para hyperlapse.
2. Calcule N = arredondar(D × F) e informe a duração efetiva N/F. Para incluir os dois extremos, exija N ≥ 2 e use intervalo T/(N−1) entre disparos. Se o temporizador arredondar o intervalo, recalcule a cobertura. Divida o comprimento do percurso por N−1 para obter o passo uniforme.
3. Verifique se exposição, gravação, deslocamento e estabilização cabem no intervalo mais curto. Reserve espaço para N vezes o tamanho médio da foto, cópias e renderização. Estime a autonomia pelo consumo medido por hora nas mesmas condições e inclua margem para atrasos.
4. Planeje foco, abertura e balanço de branco fixos, luz estável e margem para recorte. Na transição dia-noite (Holy Grail), programe mudanças graduais de obturador e ISO sem exceder o intervalo. Confira no histograma o risco de perder detalhes nas altas luzes.

Em **modo somente leitura**, entregue cálculos, premissas e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não acione equipamentos, altere fontes ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Para nova captura, teste uma sequência curta. Configure o intervalômetro ou a API compatível com horários absolutos e limite de N fotos. Verifique cada gravação e registre falhas sem disparar em rajada para compensar. Sem integração, entregue horários e posições ao operador.
2. Preserve os originais. Ordene fotos pelo horário de captura e confira a numeração. Identifique lacunas e duplicatas antes de renumerar cópias. Para vídeo, consulte os tempos de apresentação com ffprobe e selecione N amostras distribuídas pelo trecho útil. Registre repetições quando faltarem quadros.
3. No hyperlapse, rastreie pontos do fundo com OpenCV ou Blender. Descarte pontos móveis, estime transformações com RANSAC e suavize a trajetória preservando o avanço. Se houver paralaxe forte, separe trechos e revise o rastreamento. Calcule o recorte comum sem bordas vazias.
4. Para reduzir cintilação, compare a luminância de regiões estáveis com a tendência temporal suavizada. Compense saltos de exposição com ajustes graduais guiados pelos metadados. Preserve o escurecimento natural e confira sombras, ruído e luzes saturadas.
5. Monte cópias consecutivas com FFmpeg usando `-framerate F` antes de `-i`, substituindo F pela taxa final. Exporte em Full HD ou 4K conforme os pixels úteis após recorte. Se insuficientes, informe a resolução disponível. Trate áudio separadamente conforme o pedido.
6. Decodifique o resultado, confira N, taxa, duração e resolução. Revise início, fim, curvas e transições em velocidade normal para detectar saltos, cintilação, deformações e perda do ponto de referência.

## Entrega

Entregue plano de captura, mapa de tempos e arquivos, parâmetros de processamento, vídeo solicitado e limitações. Diferencie capturas verificadas de etapas que dependem do operador.

### Exemplo

Para condensar 1.195 segundos em 10 segundos a 24 fps, programe 240 fotos com 239 intervalos de 5 segundos.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [stop-motion-animation-production](../stop-motion-animation-production/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
