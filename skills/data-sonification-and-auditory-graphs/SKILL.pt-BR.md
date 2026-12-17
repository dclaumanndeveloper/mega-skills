---
name: data-sonification-and-auditory-graphs
description: "Use when converting data, charts or time series into sound, creating interactive auditory graphs or validating data sonification. Use para sonificação de dados, conversão de gráficos e planilhas em áudio e criação de gráficos sonoros acessíveis e interativos."
---

# Sonificação de dados e gráficos sonoros

## Parte 1 — Análise e planejamento

1. Defina com o público a tarefa de escuta, como reconhecer tendências, comparar séries ou localizar picos. Confirme necessidades auditivas, dispositivo, idioma, permissões de uso e limites de divulgação dos dados.
2. Preserve a fonte. Detecte datas, colunas numéricas, categorias e séries em planilhas, CSV ou dados do gráfico. Confirme unidades, fuso, separadores decimais e ordenação. Se houver apenas uma imagem, calibre os eixos e identifique valores estimados e incertezas.
3. Verifique duplicatas, lacunas, valores negativos, constantes e extremos. Calcule tendências e marque possíveis anomalias com critérios explícitos. Documente agregações e filtros. Preserve a distinção entre zero e ausência de medição.
4. Registre `variável | unidade | domínio | parâmetro sonoro | transformação | limites | legenda`. Planeje tempo, altura, timbre, ritmo e intensidade sem depender apenas de volume ou estéreo. Use a mesma escala para séries comparáveis e defina tolerâncias de tempo e frequência por formato.

Em **modo somente leitura**, preserve os originais e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Gere em Python ou JavaScript uma lista de eventos com ID da observação, série, valor, início, duração, frequência e ganho. Mapeie intervalos reais para tempos proporcionais. Sinalize compressões temporais. Use um marcador específico para lacunas e não interpole sem registrar a regra.
2. Para altura crescente em domínio linear, calcule `u=(x-min)/(max-min)` e `f=fmin*(fmax/fmin)**u`, com 0 < fmin < fmax e min < max. Para domínio constante, use tom fixo e anuncie o valor. Sinalize valores fora do domínio antes de limitar a saída.
3. Sintetize em Python ou agende os eventos com Web Audio API ou Tone.js. Use volume inicial baixo, transições suaves e margem contra saturação. Ofereça legenda sonora com referências de escala e narração opcional em voz autorizada, separada dos eventos.
4. No HTML interativo, inicie o áudio por ação do usuário. Permita pausar, repetir, ajustar velocidade e volume, isolar séries e percorrer pontos pelo teclado. Exponha data, valor e unidade ao leitor de tela sob demanda. Forneça tabela acessível e resumo textual.
5. Exporte WAV, MP3, MIDI e HTML conforme solicitado. No MIDI, documente andamento, instrumento, arredondamento de notas e perdas de precisão. Reabra as saídas e compare tempos e alturas com eventos de referência. Confira extremos, direção, lacunas, intervalos irregulares e reprodução em mono.
6. Com consentimento, peça a pessoas cegas ou com baixa visão que identifiquem tendências, picos e lacunas sem ajuda visual. Compare respostas com a fonte, registre confusões sem identificar participantes, ajuste a legenda e repita. Sem participantes, declare a compreensão pendente.

## Entrega

Entregue arquivos gerados, código reproduzível, mapa de transformação, legenda, alternativa textual e resultados por formato. Liste perdas, limitações e testes pendentes. Respeite as permissões ao incluir dados no HTML.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira ambos os arquivos.

### Exemplo

Para valores de 0 a 100 e frequências de 220 a 880 Hz, confirme que 50 produz 440 Hz. Uma célula vazia deve acionar o marcador de ausência em vez do tom de 220 Hz.

## Skills relacionadas

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [accessible-web-media-player](../accessible-web-media-player/SKILL.md)
- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
