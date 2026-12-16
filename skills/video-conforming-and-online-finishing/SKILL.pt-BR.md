---
name: video-conforming-and-online-finishing
description: "Use when conforming a locked offline edit to camera originals, rebuilding XML, AAF or EDL timelines and checking frame accuracy before grading. Use para conformar o corte aprovado, substituir proxies pelos originais de câmera e validar a montagem quadro a quadro antes da finalização online."
---

# Conformação e finalização online de vídeo

## Parte 1 — Análise e planejamento

1. Identifique a sequência aprovada por versão e obtenha o vídeo de referência com código de tempo, áudio guia, projeto ou intercâmbio e mapa de proxies. Registre início, duração em quadros, taxa racional, convenção drop-frame, resolução e proporção de pixel. Sem referência aprovada, marque a equivalência como pendente.
2. Inspecione XML, AAF ou EDL conforme o material recebido. Compare trilhas e eventos com a montagem de origem. Liste perdas de intercâmbio, especialmente camadas ausentes em EDL, sequências aninhadas, ângulos multicâmera, títulos, efeitos e curvas de velocidade.
3. Monte a ficha `evento | trilha | entrada e saída na sequência | ID de origem | rolo | entrada e saída na fonte | proxy | original | estado`. Documente se a saída inclui o último quadro. Converta tempos na base de cada clipe e verifique as margens para transições.
4. Use ffprobe ou metadados do editor para conferir cadência, resolução, orientação, canais, timecode e espaço de cor. Sinalize nomes repetidos, fontes ausentes, taxa variável, mudanças de velocidade e diferenças entre o tempo do proxy e o da câmera.

Em **modo somente leitura**, grave apenas relatórios. Não importe sequências no projeto, reconecte arquivos ou renderize. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Reconstrução e validação

1. Duplique o projeto no DaVinci Resolve ou Premiere Pro e preserve a sequência aprovada. Importe o intercâmbio compatível em uma sequência separada ou trabalhe na cópia nativa. Desative proxies, prévias e caches de baixa resolução para a conferência.
2. Reconecte por ID e mapa de origem, cruzando rolo, timecode, duração e conteúdo visual. Confirme a tomada e o ângulo. Se houver mais de um candidato, mantenha o evento pendente e registre as alternativas. Nunca escolha apenas pelo nome.
3. Reconstrua cortes, fusões, congelamentos, reversões e rampas. Verifique os quadros de origem no início, meio e fim das mudanças de velocidade. Ajuste escala, recorte e posição à resolução final preservando o enquadramento aprovado.
4. Substitua efeitos provisórios pelas versões finais aprovadas. Confira ID do plano, intervalo de quadros, margens, canal alfa e transformação de cor. Documente LUTs de visualização e mantenha-as separadas da imagem entregue para correção de cor.
5. Alinhe a referência e a sequência conformada pelo primeiro quadro de ação, descontando cartelas. Compare quadro a quadro por sobreposição ou diferença no editor ou FFmpeg. Normalize escala e cor apenas nas cópias de comparação e exclua textos de referência da análise. Inspecione diferenças antes de classificá-las.
6. Confira ambos os lados de cada corte, duração total, sincronismo do áudio guia e caminhos efetivos dos arquivos após reabrir o projeto. Registre quadro e causa de cada desvio. Repita a comparação após correções. Não libere a sequência com proxies residuais, tomadas ambíguas ou divergências sem justificativa.

## Entrega

Entregue a sequência conformada quando disponível, notas para cor e masterização e planilha XLSX com eventos, vínculos e divergências. Gere relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, versão, cobertura, evidências, severidade, ações e limites. Confira os arquivos e totais. Informe falhas de geração, ferramentas ausentes e trechos não verificados.

### Exemplo

Duas câmeras gravaram C001 com o mesmo timecode. Use o rolo e o mapa de proxies para identificar a câmera correta. Compare o primeiro e o último quadro do plano com a referência antes de confirmar o vínculo.

## Skills relacionadas

- [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
