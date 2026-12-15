---
name: 3d-scene-assembly-and-interoperability
description: "Use when assembling 3D scenes from multiple assets, managing OpenUSD layers and variants, relinking dependencies or transferring scenes across tools via FBX, Alembic, GLB or glTF. Use para montar cenas 3D, corrigir referências, gerenciar camadas e variantes OpenUSD e validar a interoperabilidade entre Blender, Maya, Houdini, Unreal Engine e Unity."
---

# Montagem e interoperabilidade de cenas 3D

## Parte 1 — Análise e planejamento

1. Identifique cena principal, contribuições de cada agente, ferramentas de origem e destino, versões e extensões instaladas. Defina o que precisa continuar editável e o que pode ser convertido em amostras ou texturas. Preserve os originais.
2. Inventarie modelos, instâncias, esqueletos, animações, câmeras, luzes, materiais, texturas e caches em `ID | responsável | versão | caminho | hash | dependências | licença | estado`. Percorra referências aninhadas e registre ciclos, arquivos ausentes, colisões de nomes e versões incompatíveis.
3. Compare unidades, eixo vertical, direção frontal, orientação dos sistemas de coordenadas, origem, pivôs, taxa de quadros, intervalo, códigos de tempo e gestão de cor. Registre uma dimensão conhecida, transformações globais e quadros de referência para comparar no destino.
4. Monte uma matriz por recurso e importador com suporte nativo, conversão, perda ou pendência. Prefira OpenUSD para composição em camadas, FBX para esqueletos e clipes compatíveis, Alembic para geometria amostrada e glTF ou GLB para entrega em tempo real. Confirme extensões e limitações nas versões usadas.

Em **modo somente leitura**, entregue inventário, matriz e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere referências, importe ativos no projeto ou exporte cenas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Em cópia versionada, automatize a montagem pelo manifesto. Carregue dependências antes dos consumidores. Use IDs estáveis e espaços de nomes por ativo. Ao repetir, atualize apenas versões alteradas. Interrompa conflitos de autoria e preserve ajustes locais em camadas separadas.
2. No OpenUSD, mantenha uma camada raiz, subcamadas por disciplina e referências para ativos reutilizáveis. Use payloads para carga sob demanda e conjuntos de variantes para alternativas. Confira ordem de força, caminhos dos prims, seleções e sobrescritas. Preserve a composição editável antes de gerar cópias achatadas.
3. Resolva caminhos relativos à camada ou ao arquivo que os declara. Confira maiúsculas, sequências, blocos UDIM e arquivos externos, inclusive em GLB. Religue por ID e hash ou mapeamento confirmado. Registre caminho antigo e novo. Não substitua arquivos ambíguos apenas pelo nome.
4. Aplique conversões de unidade e eixo uma única vez. Verifique escala, normais, hierarquia e animação da raiz. Converta restrições em curvas ou materiais procedurais em mapas somente nas cópias de entrega quando necessário. Registre recursos descartados e mantenha o projeto nativo.
5. Exporte por destino e reabra em projeto limpo, sem acesso às pastas originais. Confira referências, instâncias, variantes e contagem de objetos por tipo. Compare dimensões, poses, duração, enquadramento, luzes e materiais nos quadros inicial, intermediário, final e de mudança de estado.
6. Compare imagens pela mesma câmera com exposição e transformação de cor equivalentes. Investigue diferenças acima das tolerâncias acordadas. Repita a montagem para detectar duplicações e teste a restauração da versão anterior. Marque como pendente todo destino sem importador disponível.

## Entrega

Entregue cena mestre editável, pacotes autorizados por destino, manifesto de versões, parâmetros de conversão, instruções de remontagem e relatório de perdas e verificações. Diferencie exportação concluída de importação validada.

### Exemplo

Ao reunir um personagem do Maya, cenário do Blender e cache do Houdini, isole as contribuições por camada. Troque apenas o cenário e confira se o personagem mantém escala, tempo e contato com o chão sem duplicar a geometria.

## Skills relacionadas

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)
- [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
