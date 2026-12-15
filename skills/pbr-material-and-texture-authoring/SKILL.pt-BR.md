---
name: pbr-material-and-texture-authoring
description: "Use when authoring reusable PBR materials, seamless textures and shader maps or fixing UV distortion and channel packing. Use para criar materiais PBR e texturas sem emendas, corrigir distorções UV, configurar mapas de superfície e organizar bibliotecas reutilizáveis para Blender, Substance 3D, Unreal Engine e Unity."
---

# Criação de materiais e texturas PBR

## Parte 1 — Análise e planejamento

1. Reúna referências autorizadas, fotos com escala, malha, UVs, iluminação de referência e destino. Identifique o substrato, revestimentos e sinais de uso. Distinga propriedades medidas de estimativas visuais. Uma única foto não determina profundidade ou rugosidade exatas.
2. Defina a resposta à luz por material. Para madeira e tecido, observe direção das fibras. Para pedra, relevo e poros. Separe metal exposto de tinta, óxido e plástico. Para vidro, verifique espessura, transmissão e índice de refração compatíveis com o sombreador.
3. Estabeleça escala física de repetição, densidade de texels, distância de câmera e orçamento de memória. Escolha textura repetível, atlas ou UDIM conforme suporte. Planeje desgaste em áreas de contato, bordas e reentrâncias de acordo com o uso.
4. Registre `mapa | fonte | resolução | precisão | espaço de cor | canal | destino`. Confirme versão do motor, fluxo de metalicidade e rugosidade, convenção das normais e suporte a deslocamento. Use constantes quando não houver variação espacial.

Em **modo somente leitura**, entregue diagnóstico, matriz de mapas e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere UVs, gere imagens ou grave materiais.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Criação e validação

1. Trabalhe em cópia. Construa um grafo procedural parametrizado ou processe fotos corrigindo perspectiva e iluminação incorporada. Se usar IA, registre modelo, parâmetros e direitos de uso. Alinhe todos os mapas e compartilhe máscaras de desgaste sem copiar o mesmo contraste para cada propriedade.
2. Prepare Base Color (albedo para dielétricos) sem sombras ou brilhos fixos. Use sRGB para imagens de cor convencionais e dados lineares para Roughness, Metallic, AO, Normal e Height. Separe a oclusão ambiente (AO) da cor. Registre ponto neutro e amplitude física de Displacement. Prefira alta precisão para altura.
3. Use uma grade quadriculada para detectar estiramento e escala desigual. Corrija ilhas UV, orientação, sobreposições indevidas e margens. Para padrões repetíveis, desloque a textura em meia largura e meia altura com repetição, corrija junções e inspecione todos os mapas em mosaico 3 × 3.
4. No Blender, conecte normais tangentes por um nó Normal Map com entrada de dados sem cor. No Substance 3D, ajuste o perfil de exportação ao destino. Confira a orientação do canal verde antes de inverter. No Unreal, valide a ordem dos canais compactados. No Unity, confirme a posição de Smoothness no sombreador escolhido e converta com `1 − Roughness` quando aplicável.
5. Compare o material em superfície plana, esfera e malha final sob luz neutra e rasante. Gire a luz para verificar relevos invertidos, brilho fixo e reflexos. Teste compressão e níveis mip na distância de uso. Meça memória no destino e reduza resolução por mapa sem perder os detalhes prioritários.
6. Organize a biblioteca por família, material e versão. Inclua grafo editável, mapas, variantes, escala, sementes, dependências, licenças e perfis de importação. Reimporte em projeto limpo para detectar caminhos quebrados, canais trocados e diferenças de aparência.

## Entrega

Entregue os materiais solicitados, manifesto de mapas, configurações por destino e resultados da validação. Identifique valores estimados, ferramentas indisponíveis e testes pendentes. Não declare compatibilidade com motores que não foram testados.

### Exemplo

Para metal pintado, use uma máscara de lascas para separar tinta dielétrica de metal exposto. Se o destino pedir ORM, confira vermelho para oclusão, verde para rugosidade e azul para metalicidade. Verifique os canais isoladamente após importar.

Para planejar as fontes de luz da cena 3D e conferir a continuidade entre planos, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

Para consolidar ativos em uma cena editável e validar a transferência entre ferramentas, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Skills relacionadas

- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
