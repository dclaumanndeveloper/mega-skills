---
name: stop-motion-animation-production
description: "Use when planning stop motion animation, capturing claymation, puppets or physical cutouts and assembling numbered photo sequences. Use para planejar animação em stop motion com massinha, bonecos, recortes físicos ou objetos, fotografar poses e montar sequências fotográficas."
---

# Produção de animações em stop motion

Para condensar eventos reais em time-lapse ou hyperlapse, use [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique se haverá captura ou se as fotos já existem. Confira roteiro, áudio, duração, resolução e taxa de quadros. Para cada plano, registre escala do cenário, posição das miniaturas, pontos de apoio e marcas de continuidade.
2. Prepare uma ficha com `plano | quadros inicial e final inclusivos | ID da foto | pose | deslocamento | boca | som`. Distribua as poses ao longo do arco de movimento. Aproxime posições para desacelerar e marque pausas e contatos.
3. Multiplique segundos por fps e ajuste ao quadro inteiro acordado. A soma das durações das fotos em quadros deve fechar esse total. Conte IDs distintos para estimar fotos úteis e reserve capturas de referência e retomadas à parte.
4. Planeje câmera em tripé, foco, exposição e balanço de branco manuais. Teste luz constante com fotos sucessivas da cena imóvel e compare brilho e alinhamento. Registre a cena sem bonecos nem suportes para a composição.

Em **modo somente leitura**, entregue a ficha e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não dispare a câmera, altere fontes ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Produção e validação

1. Na captura, fixe a base dos bonecos, marque articulações dos recortes ou use gabaritos para remodelar a massinha. Sobreponha a foto anterior no Dragonframe e confira a pose após cada movimento físico do operador.
2. Automatize o disparo apenas com câmera compatível e após sinal de mãos livres do operador. Verifique se a foto abre e corresponde à pose antes de avançar. Em falha, mantenha a pose e repita com novo ID. Sem integração, use disparo manual.
3. Para fotos prontas, comece aqui. Preserve os originais, ordene numericamente por plano e confronte a lista com a ficha. Separe retomadas e sinalize lacunas ou duplicatas inesperadas. Confirme ambiguidades antes de preencher ou descartar quadros.
4. Em cópias, estabilize desvios pelas marcas fixas e corrija cintilação usando uma área de luz constante. Preserve movimentos de câmera e mudanças de luz intencionais. No Blender, mascare suportes com o fundo limpo alinhado e revise bordas e sombras.
5. No OpenToonz, ajuste as exposições pela ficha. Para fotos consecutivas mantidas por dois quadros a 24 fps, use FFmpeg com `-framerate 12` antes de `-i` e `-vf fps=24` na saída. Para durações mistas, gere uma sequência temporária com uma imagem por quadro e leia na taxa final.
6. Alinhe bocas aos fonemas da fala guia e efeitos aos contatos. Confira o vídeo decodificado quadro a quadro e em velocidade normal. Verifique contagem, duração, sincronia, continuidade e ausência de mãos ou suportes indesejados.

## Entrega

Entregue ficha, mapa de arquivos, sequência ou vídeo solicitado, parâmetros e pendências de recaptura. Indique quais etapas foram executadas e quais dependem de equipamento ou software indisponível.

### Exemplo

Quatro segundos a 24 fps exigem 96 quadros. Com duas exposições por pose e sem pausas extras, planeje 48 fotos distintas.

## Skills relacionadas

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
