---
name: visual-effects-and-compositing
description: "Use when compositing VFX into live footage, keying green screens, rotoscoping, tracking cameras or integrating 3D objects and set extensions. Use para criar efeitos visuais, fazer composição digital, chroma key, rotoscopia e rastreamento 2D ou 3D em filmagens reais."
---

# Efeitos visuais e composição digital

## Parte 1 — Análise e planejamento

1. Reúna filmagem original, referência, elementos autorizados, versão do corte e destino. Preserve as fontes. Confirme resolução, cadência, intervalo de quadros, margens de edição, espaço de cor e convenção do canal alfa.
2. Examine lente, distorção, horizonte, perspectiva, paralaxe, profundidade de campo, movimento e oclusões. Registre direção e dureza da luz, sombras, reflexos, granulação e desfoque de movimento. Solicite referência de escala ou tomada do cenário vazio se indispensável.
3. Planeje cada plano em `ID | quadros | efeito | camadas | recorte | rastreamento | risco | critério de aceite`. Use rastreamento pontual para posição, planar para superfícies rígidas planas e reconstrução de câmera 3D para mudanças de perspectiva com paralaxe suficiente.
4. Confira ferramentas e recursos locais. Considere Blender para cenas 3D, Fusion ou After Effects para composição, OpenCV para rastreamento e FFmpeg para testes e conversão. Estime tempo, memória e armazenamento com uma amostra do trecho mais difícil.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere o projeto nem inicie renderizações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Produção e validação

1. Trabalhe em cópia com gestão de cor e composição em luz linear quando adequada. Corrija distorção da lente antes do rastreamento quando necessário. Para fundo verde, amostre a cor, combine máscaras de núcleo e bordas e reduza reflexos verdes. Use rotoscopia nos cruzamentos e preserve cabelos, transparência e movimento.
2. Separe movimento da câmera e do objeto. Exclua elementos móveis da solução de câmera. Confira pontos independentes e erro de reprojeção em pixels. Teste uma grade sobre a superfície ao longo do plano. Se houver deslizamento, refaça o rastreamento ou limite a inserção ao plano válido.
3. Posicione objetos virtuais e extensões de cenário com escala, perspectiva e oclusões coerentes. Reproduza iluminação, sombras de contato e reflexos. Para chuva, fumaça ou partículas, ajuste gravidade, vento, profundidade e interação com a cena. Registre sementes e versões da simulação.
4. Componha as camadas respeitando alfa direto ou pré-multiplicado. Ajuste foco, exposição e desfoque. Reaplique a distorção uma única vez se removida e iguale o grão. Preserve a origem de elementos gerados por IA e sinalize reconstruções em contexto documental.
5. Inspecione o alfa sobre preto e branco. Revise em movimento e a 100% nos extremos, oclusões e mudanças de luz. Procure halos, vazamentos, oscilação das bordas, objetos flutuantes e cortes de sombra. Compare antes e depois e repita o teste após corrigir.
6. Renderize no formato da montagem, com alfa quando solicitado. Reimporte e verifique duração, numeração, transparência, cor e continuidade entre planos. Preserve camadas editáveis e registre limitações de ferramentas ausentes.

## Entrega

Entregue planos finalizados, projeto, máscaras, dados de rastreamento, parâmetros, comparativos e verificações por plano. Diferencie prévias de arquivos finais e liste efeitos e testes pendentes.

### Exemplo

Com fundo azul na entrada 0 e objeto vermelho sobre verde puro na entrada 1, teste o filtro FFmpeg `[1:v]chromakey=0x00FF00:0.10:0.05[fg];[0:v][fg]overlay`. Confira o fundo azul e o objeto vermelho ao longo do clipe. Recalibre a chave para a iluminação de cada tomada real.

Para reconstruir objetos ou ambientes a partir de várias vistas, use [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md).

Para simular líquidos, ondas e interação da água com objetos, use [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md).

Para gerar fumaça, fogo e efeitos atmosféricos volumétricos, use [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md).

Para simular a dinâmica, as articulações e a fragmentação de objetos sólidos, use [rigid-body-and-fracture-simulation](../rigid-body-and-fracture-simulation/SKILL.md).

## Skills relacionadas

- [professional-video-editing](../professional-video-editing/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [synthetic-media-provenance](../synthetic-media-provenance/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
