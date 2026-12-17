---
name: photogrammetry-and-3d-reconstruction
description: "Use when reconstructing 3D models from photos or video with photogrammetry, NeRF or Gaussian Splatting, validating scale or optimizing scanned meshes. Use para reconstrução 3D de objetos e ambientes a partir de fotos ou vídeos, fotogrametria, validação de escala e otimização de malhas digitalizadas."
---

# Fotogrametria e reconstrução 3D

Para animar um produto 3D com rotação, montagem ou vista explodida, use [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md).

Para projetar animações sobre superfícies físicas e calibrar projetores, use [projection-mapping-and-immersive-visuals](../projection-mapping-and-immersive-visuals/SKILL.md).

## Parte 1 — Análise e planejamento

1. Defina objeto ou ambiente, uso final, tolerância dimensional, vistas necessárias, formatos, orçamento de polígonos, memória e equipamento. Preserve originais e calibração. Confirme permissões antes de enviar capturas a terceiros e proteja rostos e localização.
2. Examine nitidez, exposição, distância focal, movimento, sobreposição e paralaxe. Em vídeos, selecione quadros nítidos com deslocamento real da câmera. Descarte duplicatas e reserve vistas independentes para validação.
3. Planeje órbitas sobrepostas em alturas distintas, luz difusa, foco e exposição estáveis. Inclua referência de escala e outra medida para conferência. Em mesa giratória, mascare o fundo fixo. Identifique reflexos, transparências, áreas lisas e oclusões que exigem novas tomadas.
4. Para malha editável ou medição, prefira fotogrametria com reconstrução multivista. Para sintetizar novas vistas, avalie NeRF ou Gaussian Splatting conforme GPU e reprodutor. Essas representações não garantem geometria métrica. Com uma única foto, trate faces ocultas geradas por IA como estimativas.

Em **modo somente leitura**, entregue mapa de cobertura, plano de captura e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere fontes nem inicie reconstrução ou treinamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Reconstrução e validação

1. Em cópias, calibre lentes, corresponda pontos entre vistas e estime poses com estrutura a partir do movimento (SfM). Triangule e refine câmeras e pontos em conjunto. Examine vistas registradas, componentes desconectados e erro de reprojeção em pixels. Se a cobertura falhar, recapture antes de densificar.
2. Oriente os eixos e ajuste a escala pela distância conhecida. Compare uma medida independente com a referência e registre erro absoluto e relativo. Sem referência métrica confiável, declare escala relativa. Erro baixo de reprojeção sozinho não comprova precisão dimensional.
3. Para fotogrametria, estime profundidade multivista, funda os mapas em nuvem densa e gere a malha. Remova pontos espúrios, corrija normais e interseções e documente buracos preenchidos. Preserve o mestre detalhado e diferencie superfícies observadas de inferidas.
4. Para NeRF ou Gaussian Splatting, treine com imagens e poses alinhadas. Salve configurações e checkpoints. Examine vistas reservadas e trajetórias intermediárias em busca de artefatos flutuantes e cintilação. Entregue representação e visualizador compatíveis. Valide separadamente qualquer malha extraída.
5. Para malhas, faça retopologia, abra UVs e projete texturas. Reduza sombras incorporadas no albedo. Transfira normais do mestre e identifique rugosidade e metalicidade estimadas. Gere níveis de detalhe (LOD) e compare silhueta, costuras, materiais PBR e desempenho no destino.
6. Exporte conforme suporte em GLB, glTF, OBJ, FBX ou USDZ. Inclua texturas externas e registre perdas de material. Reimporte em ambiente limpo e confira unidades, eixos, escala, normais e aparência contra as vistas reservadas. Rejeite a entrega métrica se exceder a tolerância acordada.

## Entrega

Entregue fontes permitidas, mapa de câmeras, modelo, versões otimizadas, parâmetros reproduzíveis e relatório de cobertura, medidas e testes. Se faltar ferramenta, GPU ou captura, indique saídas pendentes e a próxima tomada ou etapa necessária.

### Exemplo

Para um par estéreo retificado com câmeras paralelas e pontos principais alinhados, calcule `Z = f × B / d`. Com focal de 800 px, base de 0,20 m e disparidade de 80 px, a profundidade é 2 m. Rejeite disparidade nula e confira a projeção em uma terceira vista.

Para criar e validar materiais PBR reutilizáveis e seus mapas, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

Para consolidar ativos em uma cena editável e validar a transferência entre ferramentas, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Skills relacionadas

- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
