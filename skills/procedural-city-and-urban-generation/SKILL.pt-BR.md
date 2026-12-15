---
name: procedural-city-and-urban-generation
description: "Use when generating procedural 3D cities, street networks, blocks, lots and modular buildings from a brief or OpenStreetMap. Use para gerar cidades e cenários urbanos 3D, bairros, ruas, quarteirões, lotes e fachadas procedurais a partir de descrições ou dados geográficos."
---

# Geração procedural de cidades e ambientes urbanos 3D

## Parte 1 — Análise e planejamento

1. Converta a descrição ou referência em um plano por bairro. Registre época, estilo arquitetônico, usos, densidade, marcos, alturas, recuos e variações de fachada. Defina percursos de câmera e distâncias de observação.
2. Identifique extensão, relevo, água, escala e origem local. Para OpenStreetMap, registre recorte, data, fonte, atribuição e obrigações da ODbL conforme a entrega. Reprojete coordenadas para um sistema métrico local e preserve IDs e transformação inversa. Separe dados observados de inferências artísticas.
3. Mapeie `bairro | via | largura | calçada | quarteirão | lote | ocupação | pavimentos`. Planeje cruzamentos, pontes, túneis e conexões entre blocos. Reserve praças, árvores e circulação de pedestres antes de distribuir edifícios.
4. Defina sementes estáveis por bairro e lote, biblioteca de módulos autorizados, orçamento de memória, geometria e tempo por quadro. Escolha um piloto com esquina, desnível e transição entre bairros. Defina tolerâncias para sobreposição, recuo e continuidade.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena nem execute geradores.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender Geometry Nodes, use curvas para vias e instâncias para módulos. No Houdini, propague atributos de ruas e lotes. No Unreal Engine PCG, filtre pontos por máscaras e atributos. Exponha parâmetros e preserve edições manuais ao regenerar.
2. Importe ou gere o grafo viário. Conecte cruzamentos no mesmo nível e preserve a separação vertical de pontes e túneis. Ajuste ruas e calçadas ao terreno, confira rampas e continuidade nas bordas. Verifique rotas entre pontos conhecidos e revise pontas soltas inesperadas.
3. Subtraia faixas viárias, água e áreas reservadas. Extraia quarteirões fechados e divida-os em lotes com acesso à rua. Aplique recuos e teste os polígonos reais, inclusive pátios e furos. Registre lotes inviáveis. Preserve edificações existentes quando houver geometria confiável.
4. Gere casas, edifícios e torres por tipologia. Prefira altura explícita e documente estimativas por pavimento. Oriente entradas para a via, adapte fundações ao declive e instancie janelas, fachadas, coberturas e materiais. Varie detalhes sem romper a identidade do bairro.
5. Distribua postes, bancos e árvores por distância mínima, evitando portas, travessias e pistas. Prepare iluminação diurna e noturna. Confira sombras, janelas emissivas e legibilidade no percurso previsto.
6. Use instanciamento, níveis de detalhe (LOD) e carregamento por região. Percorra as divisas e meça tempo por quadro e memória. Verifique colisões, objetos flutuantes, repetição e mudanças bruscas de detalhe. Regenere com a mesma semente e compare IDs e posições.

## Entrega

Entregue cena editável, grafo viário, lotes, regras, sementes, ativos, atribuições, prévias e resultados por bairro. Registre suposições e destinos não testados. Se faltar ferramenta, entregue o plano e identifique saídas pendentes. Não apresente geometria inferida como levantamento cadastral.

### Exemplo

No Blender 4.3.2, execute `scripts/city_pilot.py` pelo editor de texto em uma cena vazia. O piloto cria uma coleção sem salvar arquivos e verifica 36 volumes em nove quarteirões com ruas de 12 m e recuos de 3 m. Usa limites retangulares alinhados aos eixos. Para lotes irregulares, valide os polígonos.

Para animar o fluxo de pedestres e veículos no cenário, use [crowd-and-traffic-simulation](../crowd-and-traffic-simulation/SKILL.md).

Para modelar e mobiliar interiores a partir de plantas e medidas, use [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md).

## Skills relacionadas

- [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
