---
name: accessible-sheet-music-and-braille-notation
description: "Use when recovering sheet music with optical music recognition (OMR), preparing large-print scores, MusicXML, MIDI practice tracks or braille music notation. Use para adaptar partituras acessíveis, reconhecer notas com OMR, produzir partituras ampliadas, áudio por instrumento e musicografia braille em BRF."
---

# Partituras acessíveis e musicografia braille

## Parte 1 — Análise e planejamento

1. Confirme obra, edição, direitos de adaptação e distribuição, instrumentos, partes solicitadas e necessidades de leitura do músico. Preserve a fonte. Identifique arquivo editável, MusicXML, MIDI, PDF, imagem ou partitura em papel a digitalizar.
2. Inventarie por parte as vozes, claves, armaduras, tonalidades, fórmulas de compasso, anacruses, andamentos, sinais de repetição, letras e marcas de ensaio. Distinga altura escrita e som real dos instrumentos transpositores.
3. Consulte o manual de musicografia braille aplicável e registre edição, convenções locais e organização preferida pelo leitor. Confirme dimensões da página, células por linha e perfil da impressora ou linha braille. Para baixa visão, combine tamanho da pauta, contraste, suporte e distância de leitura.
4. Mapeie `parte | voz | compasso | página de origem | destino | dúvida | revisão`. Defina trechos críticos, responsáveis pela revisão musical e tátil e formatos de entrega.

Em **modo somente leitura**, preserve arquivos e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Prefira a fonte de notação editável. Para páginas impressas, digitalize sem cortar pautas, corrija a inclinação e use Audiveris ou outro OMR compatível. Exporte MusicXML e confira cada sistema contra o original. Marque símbolos incertos para revisão manual.
2. Abra a partitura no MuseScore ou editor compatível. Para MIDI de entrada, revise quantização, separação de vozes e grafia enarmônica. Registre informações ausentes. Preserve o mestre editável e compare notas, pausas, durações por voz, quiálteras, ligaduras, articulações e repetições por compasso.
3. Gere a versão ampliada ajustando pauta, espaçamento, letras, quebras de sistema e viradas de página. Exporte PDF e confira cortes e colisões no tamanho final. Preserve números de compasso e referências de ensaio entre versões.
4. Transcreva a partir da partitura revisada com ferramenta específica de musicografia braille ou transcritor qualificado. Confira sinais de oitava, valores rítmicos, intervalos, acordes, vozes simultâneas e indicação das mãos. Trate as letras pelo código textual aplicável. Exporte BRF na codificação do destino e evite retradução na impressão.
5. Exporte MusicXML e MIDI. Renderize áudio de referência por instrumento, identificando parte e andamento. Confira entradas, afinação, som real e percurso das repetições. A reprodução não comprova a fidelidade da notação.
6. Reabra as saídas e peça a músicos que comparem trechos críticos com o original. Solicite revisão a especialista em musicografia braille e leitura por músico fluente no suporte final. Registre divergências por compasso, corrija o mestre e regenere as partes afetadas. Declare testes não realizados como pendentes.

## Entrega

Entregue os formatos solicitados disponíveis, mestre editável, mapa de compassos, versões das ferramentas e registro de perdas e aprovações. Sem conversor musical ou revisão especializada, identifique a pendência e não apresente o BRF como validado.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira ambos os arquivos.

### Exemplo

Para clarinete em si bemol, confira se um dó escrito soa como si bemol um tom abaixo. Preserve a nota escrita na parte do músico e evite aplicar a transposição duas vezes no áudio.

## Skills relacionadas

- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
