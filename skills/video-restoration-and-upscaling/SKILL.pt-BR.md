---
name: video-restoration-and-upscaling
description: "Use when restoring degraded footage, deinterlacing VHS transfers, reducing compression artifacts, flicker and noise, or testing AI video upscaling and frame interpolation. Use para restaurar vídeos antigos ou pixelados, desentrelaçar VHS, reduzir ruído e cintilação, ampliar resolução com IA e interpolar quadros."
---

# Restauração e ampliação de vídeos

Para câmera lenta e rampas de velocidade sincronizadas com impactos, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

## Parte 1 — Análise e diagnóstico

1. Localize o melhor mestre, projeto e digitalização disponíveis. Preserve os originais, registre origem e permissões e trabalhe em cópia. Confirme destino, intenção estética e exigência de fidelidade documental.
2. Inspecione com ffprobe ou equivalente dimensões, proporção do pixel, cadência, ordem dos campos, marcas de tempo, cor e faixas. Procure erros de decodificação. Confira movimento quadro a quadro para distinguir entrelaçamento, telecine, duplicações e pausas intencionais.
3. Mapeie por trecho pixelização, blocos, desfoque, ruído, tremores, cintilação e quadros danificados. Compare captura, projeto e exportação. Se apenas a entrega estiver ruim, recodifique do mestre. Para animação editável, corrija texturas, amostragem e resolução na origem e renderize novamente.
4. Escolha amostras com movimento, cortes, rostos, texto e áreas escuras. Estime o ganho plausível e o custo por minuto. Separe danos corrigíveis de informação ausente. Nunca prometa recuperar detalhe perdido nem tente reverter ocultações de privacidade.

Em **modo somente leitura**, entregue o diagnóstico e o plano em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não modifique mídias nem execute restauração.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Restauração e validação

1. Teste em cópias curtas e registre parâmetros por plano. Para VHS com instabilidade de base de tempo, considere nova captura com correção antes de filtrar. Desfaça telecine somente com cadência confirmada. Desentrelaçe vídeo realmente entrelaçado respeitando a ordem dos campos. Preserve trechos progressivos.
2. Estabilize tremor involuntário com limite de recorte e verifique bordas. Corrija cintilação sem apagar flashes intencionais. Reduza blocos e ruído gradualmente antes de aplicar nitidez. Preserve grão, linhas e textura. Prefira recuperar quadros de outra cópia e marque substituições sintetizadas por tempo.
3. Compare redimensionamento convencional com super-resolução por IA na mesma escala. Teste Full HD, 4K ou 8K conforme destino, proporção, fonte e recursos. Rejeite contornos falsos, letras alteradas, rostos inventados ou texturas instáveis. Para acervo, mantenha uma versão sem reconstrução generativa.
4. Interpole para 60 FPS apenas se solicitado e compatível com a intenção do movimento. Separe cortes e proteja poses mantidas em animação. Confira oclusões, duplicações e deformações. Mantenha duração e sincronismo com o áudio.
5. Compare antes e depois em tempos alinhados, em reprodução e em recortes a 100%. Meça erros de decodificação, duração, quadros e deriva audiovisual. Use PSNR, SSIM ou VMAF apenas com referência limpa e alinhada na mesma escala. Sem ela, documente defeitos observados por trecho e não atribua ganho de fidelidade a detalhes gerados.
6. Reverta etapas que criem rastros, halos ou perda de informação. Processe o restante com os ajustes aprovados. Reabra o mestre restaurado e confira cor, geometria, áudio, legendas e pontos críticos antes da exportação final.

## Entrega

Entregue mestre restaurado, comparativos, métricas com método, parâmetros reproduzíveis, versões dos modelos, lista de intervenções sintéticas e limitações. Se faltar ferramenta, identifique etapas não executadas e entregue o plano sem alegar melhoria medida.

### Exemplo

Para um trecho confirmado de 30 quadros entrelaçados por segundo com campo superior primeiro, teste `ffmpeg -i entrada.mkv -vf bwdif=mode=send_field:parity=tff:deint=all -c:v ffv1 teste.mkv`. Em 2 s, espere 120 quadros progressivos e a mesma duração. Cada campo origina um quadro. Isso não exige interpolação temporal por IA.

## Skills relacionadas

- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [synthetic-media-provenance](../synthetic-media-provenance/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
