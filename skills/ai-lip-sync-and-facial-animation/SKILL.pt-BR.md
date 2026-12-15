---
name: ai-lip-sync-and-facial-animation
description: "Use when generating audio-driven lip sync and facial animation for 2D or 3D characters, aligning phonemes to visemes or correcting mouth shapes. Use para sincronização labial e animação facial por IA a partir da fala, mapeamento de fonemas para visemas e ajuste de expressões em personagens 2D ou 3D."
---

# Sincronização labial e animação facial por IA

## Parte 1 — Análise e planejamento

1. Reúna áudio final por falante, transcrição, idioma, variante regional, roteiro, personagem e versão do corte. Confira autorização para uso de voz e imagem e para processamento externo. Use gravação ou síntese autorizada. Não atribua falas fabricadas a pessoas reais.
2. Identifique início do clipe, taxa de quadros, cortes, mudanças de velocidade, ruídos, sobreposições, pausas e respirações. Separe falantes e vincule cada trecho ao personagem correto. Marque fala fora de quadro e bocas ocultas.
3. Inspecione a pose neutra, desenhos de boca 2D ou controles 3D de lábios, mandíbula, língua, pálpebras e olhar. Registre limites e canais já animados pela captura de movimentos. Defina qual camada controla cada região para evitar transformações duplicadas.
4. Escolha um alinhador compatível com o idioma. Planeje uma amostra com fala rápida, pausas e mudanças de expressão. Use ritmo, entonação, ênfase e direção da cena para propor emoções, sem presumir o estado emocional do falante.

Em **modo somente leitura**, entregue diagnóstico e plano em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não modifique áudio, rig ou animação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Alinhe a transcrição revisada ao áudio com um modelo de alinhamento forçado. Registre `falante | início | fim | fonema | visema | confiança | ajuste`. Confira nomes, sotaques e trechos incertos por escuta. Realinhe cada dublagem com sua própria gravação.
2. Mapeie sons a formas visíveis conforme o idioma e o personagem. Para português, teste lábios fechados em /p b m/, lábio inferior junto aos dentes superiores em /f v/ e arredondamento em /u/. Agrupe formas equivalentes e module transições pelos sons vizinhos. Preserve fechamentos rápidos.
3. Em taxa constante e velocidade normal, calcule cada quadro como `quadro inicial + arredondar(segundos desde o início do áudio × fps)` usando a taxa exata. Não acumule durações arredondadas. Em taxa variável ou trechos remapeados, use os tempos de apresentação e o mapa da edição. Revise eventos que caiam no mesmo quadro.
4. Em 2D, selecione desenhos ou interpole deformadores. Em 3D, gere curvas editáveis de controles ou blendshapes. Coordene mandíbula, lábios e língua sem atravessar dentes. Relaxe a articulação no silêncio e preserve respiração e expressão.
5. Anime sobrancelhas, olhar, piscadas e microexpressões em camada separada conforme a intenção da cena. Limite combinações conflitantes, mantenha o alvo do olhar e evite piscadas periódicas ou movimentos em cada sílaba.
6. Reproduza a prévia e a exportação final em velocidade normal e quadro a quadro. Compare fechamentos e solturas com a fala no início, meio e fim. Meça desvios em quadros e milissegundos, descontando antecipações planejadas. Corrija atraso constante na camada facial, investigue a base de tempo se houver deriva e realinhe erros locais. Repita após exportar.

## Entrega

Entregue tabela de alinhamento por idioma, mapa de controles, animação editável, prévia e medições antes e depois. Registre limitações e revisões manuais. Sem modelo, rig ou renderizador, entregue o que foi possível e identifique tempos estimados e testes pendentes.

### Exemplo

Se a fala começar no quadro 100 a 24 fps, um evento em 0,5 s corresponde ao quadro 112. Para a soltura de /p/ nesse instante, confira o fechamento anterior e a abertura para a vogal seguinte.

Para criar atuação corporal original por quadros-chave a partir do roteiro, use [character-keyframe-animation](../character-keyframe-animation/SKILL.md).

Para desenhar a ação em 2D quadro a quadro e controlar a exposição de cada desenho, use [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md).

Para articular uma ilustração em camadas e reutilizar os movimentos em outros planos, use [2d-character-rigging-and-cutout-animation](../2d-character-rigging-and-cutout-animation/SKILL.md).

## Skills relacionadas

- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
