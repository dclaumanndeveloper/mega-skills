---
name: cinematic-lighting-and-light-direction
description: "Use when designing cinematic lighting for 3D scenes, setting up three-point lighting, HDRI and global illumination or matching light across shots. Use para direção de luz cinematográfica em cenas 3D, iluminação de três pontos, luz indireta, sombras e continuidade luminosa entre planos no Blender, Unreal Engine e Unity."
---

# Iluminação cinematográfica e direção de luz em 3D

## Parte 1 — Análise e planejamento

1. Leia roteiro, referências e sequência de câmeras. Identifique o ponto de atenção, a emoção e o que deve permanecer oculto ou legível. Observe direção das sombras, reflexos, contraste e separação entre sujeito e fundo nas referências.
2. Confira escala, materiais, posição e movimento dos sujeitos, horários, janelas e luminárias visíveis. Registre motor, versão, exposição, balanço de branco, transformação de visualização e destino SDR ou HDR. Preserve uma referência da configuração original.
3. Mapeie `plano | fonte motivadora | direção no cenário | tamanho | intensidade e unidade | cor ou temperatura | contraste | transição`. Planeje luz principal, preenchimento e contraluz conforme a cena. Marque mudanças intencionais de horário e atmosfera.
4. Escolha regiões comparáveis do sujeito e fundo para medir continuidade. Defina tolerâncias de exposição, perda de detalhes, ruído e tempo por quadro conforme o destino. Separe ajustes de iluminação, enquadramento, materiais e correção de cor.

Em **modo somente leitura**, entregue o mapa de luz e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, grave mapas de luz ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia versionada. Fixe exposição e balanço de branco durante a comparação. Agrupe e nomeie fontes por função. Isole a principal, ajuste o tamanho aparente pela suavidade das sombras e acrescente preenchimento e contraluz apenas onde melhorarem a leitura.
2. Para exteriores diurnos, alinhe sol, céu e orientação do HDRI com a referência. Verifique licença, espaço de cor e duplicação de sombras solares. Para interiores e cenas noturnas, motive fontes artificiais por janelas, luminárias ou letreiros. Controle reflexos com fontes de área, rebatedores e bloqueadores.
3. No Blender, confira World, luzes e rebotes no Cycles ou recursos de iluminação indireta da versão do Eevee. No Unreal, verifique suporte a Lumen ou iluminação pré-calculada. No Unity, identifique o pipeline e configure luzes, sondas e mapas compatíveis. Recalcule dados estáticos após mudanças relevantes.
4. Anime direção, intensidade e cor em curvas editáveis para transições de horário. Use fontes dinâmicas para mudanças que mapas estáticos não reproduzem. Compare os quadros adjacentes aos cortes e preserve a posição das fontes no cenário quando a câmera mudar de lado.
5. Confira sombras de contato, vazamentos, reflexos, pele e materiais sob movimento. Use histograma ou falsa cor para localizar perda de detalhes. Para luminâncias lineares positivas e comparáveis, calcule a variação em pontos de exposição com `log2(Y_final / Y_inicial)`. Não use valores de pixels já comprimidos pela curva de exibição.
6. Compare quadros consecutivos no destino e procure cintilação, ruído e mudanças automáticas de exposição. Ajuste uma variável por vez, como amostras, resolução das sombras ou alcance das luzes. Meça desempenho e reverta ajustes que prejudiquem a intenção ou a continuidade.

## Entrega

Entregue mapa de luz, configurações editáveis, curvas, parâmetros por motor e verificações por plano. Registre desvios intencionais, limitações e testes pendentes. Se faltar cena ou motor, forneça o plano e identifique os ajustes ainda não executados.

### Exemplo

Em um diálogo junto à janela, mantenha a luz principal ancorada na janela no plano e no contraplano. Se a luminância linear da mesma superfície neutra passar de 0,18 para 0,36, investigue o aumento de um ponto de exposição antes de alterar o preenchimento.

## Skills relacionadas

- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md)
- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
