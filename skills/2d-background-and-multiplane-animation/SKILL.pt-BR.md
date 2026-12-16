---
name: 2d-background-and-multiplane-animation
description: "Use when painting layered 2D backgrounds, animating multiplane parallax, looping scenery or creating independent environmental motion. Use para criar cenários 2D em camadas, animação multiplano com paralaxe 2.5D, fundos contínuos e movimento próprio de árvores, nuvens e água."
---

# Cenários 2D e animação multiplano

## Parte 1 — Análise e planejamento

1. Leia roteiro, storyboard e referências autorizadas. Registre estilo, paleta, horário, direção da luz, duração, cadência e formatos de saída. Identifique a ação principal e as regiões que devem continuar legíveis.
2. Desenhe a linha do horizonte, pontos de fuga, plano do chão e escala do personagem. Marque trajetórias, contatos e momentos em que elementos do cenário passam à frente ou atrás do personagem.
3. Mapeie `camada | profundidade | referência de escala | deslocamento | movimento local | duração do ciclo | máscara`. Separe primeiro plano, plano da ação, fundo e céu. Defina onde o vento, a correnteza ou outro estímulo altera a cena.
4. Projete os limites do enquadramento em cada camada ao longo da trajetória da câmera. Reserve arte além das bordas para deslocamentos, rotações e formatos alternativos. Identifique regiões ocultas que precisarão ser desenhadas quando a câmera mudar de posição.

Em **modo somente leitura**, entregue mapa de camadas, plano de movimento e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere arquivos, desenhe ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Criação e validação

1. Trabalhe em cópia versionada. Ilustre camadas separadas com registro comum e transparência. Complete áreas antes encobertas e confira as bordas sobre fundos claros e escuros. Preserve a perspectiva e ajuste contraste e detalhe conforme a distância.
2. No Blender Grease Pencil ou After Effects, distribua os planos em profundidade e ajuste a escala pela câmera inicial. No Toon Boom Harmony, organize os planos com controles de transformação. No OpenToonz, posicione colunas e câmera no Stage Schematic. Confira os recursos da versão instalada.
3. Em perspectiva, use deslocamento lateral da câmera para obter paralaxe e verifique se elementos próximos percorrem mais pixels que os distantes. Em projeção ortográfica, anime deslocamentos relativos por camada. Não aplique a mesma compensação duas vezes.
4. Anime a ação local com desenhos ou controles articulados. Mantenha raízes fixas e varie a flexão dos galhos. Faça nuvens evoluírem com o vento e desenhe ondas, espuma e reflexos segundo a correnteza. Para transições diurnas e noturnas, coordene céu, sombras, luzes e paleta do personagem.
5. Para fundos contínuos, combine as bordas de cada módulo e repita cópias além do enquadramento. Feche o ciclo com deslocamento equivalente a um número inteiro de módulos e fases locais compatíveis. Evite duplicar o quadro final. Guarde os módulos e ciclos separadamente para reutilização.
6. Fixe a câmera e desative a paralaxe simulada para verificar o movimento próprio. Depois pause a ação local e percorra a trajetória para inspecionar lacunas, emendas e oclusões. Reative tudo e confira apoios, sombras de contato e legibilidade do personagem durante dois ciclos. Se apenas a câmera se mover, classifique a saída como estudo de câmera.

## Entrega

Entregue arquivos editáveis em camadas, mapa de profundidade por plano, ciclos, configurações de câmera, saídas solicitadas e resultados das verificações. Registre limitações e testes pendentes. Sem editor compatível, entregue o plano e identifique os elementos ainda não produzidos.

### Exemplo

Em uma caminhada junto ao rio, mantenha a margem no plano dos pés e deixe a vegetação próxima cruzar a tela mais rápido que as colinas. Com a câmera parada, confira se as folhas continuam oscilando e se a espuma acompanha a água.

## Skills relacionadas

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [2d-character-rigging-and-cutout-animation](../2d-character-rigging-and-cutout-animation/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
