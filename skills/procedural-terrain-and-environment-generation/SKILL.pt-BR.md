---
name: procedural-terrain-and-environment-generation
description: "Use when generating procedural 3D landscapes, heightmaps, erosion, biomes and vegetation scattering in Blender Geometry Nodes, Houdini or Unreal Engine PCG. Use para gerar terrenos e ambientes naturais 3D, mapas de altura, erosão, biomas e distribuição procedural de vegetação e rochas."
---

# Geração procedural de terrenos e ambientes naturais 3D

## Parte 1 — Análise e planejamento

1. Converta a descrição em um plano de paisagem com clima, estação, biomas, montanhas, vales, florestas ou desertos. Identifique trajetórias de câmera, áreas navegáveis, linhas de visão e elementos que devem permanecer visíveis.
2. Defina extensão, unidades, origem, nível da água, altitude e espaçamento entre amostras. Para dados geográficos, registre fonte, licença, projeção, referência vertical e lacunas. Diferencie formações inventadas de elevações medidas.
3. Mapeie `bioma | altitude | inclinação | umidade | substrato | espécies | densidade | exclusões`. Reserve leitos, trilhas, construções e margens. Planeje transições graduais entre biomas e selecione ativos autorizados.
4. Estime vértices, instâncias, memória, chamadas de desenho e tempo por quadro na plataforma alvo. Escolha um trecho piloto com água, encosta e fronteira entre blocos. Registre sementes independentes para relevo, erosão e vegetação.

Em **modo somente leitura**, entregue plano, critérios de aceitação e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não modifique a cena nem gere mapas ou instâncias.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender, combine deslocamento da malha com Geometry Nodes. No Houdini, use HeightField e suas máscaras. No Unreal, importe o relevo no Landscape e amostre a superfície no PCG. Exponha sementes, escala, amplitudes e densidades para edição.
2. Construa primeiro as formas amplas e depois os detalhes em camadas de ruído. Use coordenadas globais nas bordas dos blocos. Preserve o mapa original e aplique erosão visual térmica ou hidráulica em camada separada. Use margens sobrepostas durante a erosão e confira alturas e normais nas costuras.
3. Derive declividade, direção de drenagem e fluxo acumulado. Trace rios a partir das áreas de concentração, esculpa canais e verifique continuidade até lagos ou saídas. Corrija trechos que sobem sem justificativa. Entregue os leitos e máscaras à etapa de simulação da água.
4. Misture materiais de rocha, solo, areia e cobertura vegetal por inclinação, altitude e umidade. Ajuste escala das texturas, normais e rugosidade. Verifique repetição e estiramento em penhascos sob a iluminação final e com a atmosfera prevista.
5. Distribua árvores, arbustos, capim e pedras por máscaras e distância mínima. Varie escala e orientação dentro dos limites de cada espécie. Projete raízes no solo e confira objetos flutuantes, sobreposições e invasão de áreas excluídas. Anime o vento com raízes fixas e variação de fase por instância.
6. Reutilize geometria por instanciamento e configure níveis de detalhe (LOD) e descarte por distância. Percorra a cena para detectar mudanças bruscas, lacunas e perda de silhueta. Meça desempenho no destino. Repita com as mesmas sementes e compare alturas e posições. Altere uma semente por vez e verifique as dependências.

## Entrega

Entregue cena editável, grafo ou script, mapas de altura e máscaras, catálogo de ativos, sementes, versões, prévias e medições. Documente como regenerar cada bloco e liste limitações, formatos e motores não testados. Sem ferramenta 3D, entregue o plano e identifique as saídas pendentes.

### Exemplo

No Blender 4.3.2, gere um terreno de 64 × 64 m com 65 × 65 vértices. No Geometry Nodes, distribua pontos em faces com inclinação de até 25° e todos os vértices acima de 0,10 m. Execute duas vezes com semente 7 e compare alturas e posições ordenadas. Repita com semente 8 e confirme a variação sem violar a máscara.

Para gerar ruas, quarteirões e edifícios sobre o relevo, use [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md).

Para criar e validar materiais PBR reutilizáveis e seus mapas, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

## Skills relacionadas

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
