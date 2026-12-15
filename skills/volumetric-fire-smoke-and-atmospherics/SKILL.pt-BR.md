---
name: volumetric-fire-smoke-and-atmospherics
description: "Use when creating volumetric fire, smoke, fog, clouds, steam, dust or light shafts in 3D and validating OpenVDB caches. Use para simular fogo, fumaça, neblina, nuvens, vapor, poeira e iluminação volumétrica em cenas 3D com Mantaflow, Houdini Pyro ou Niagara."
---

# Fogo, fumaça e efeitos atmosféricos volumétricos em 3D

## Parte 1 — Análise e planejamento

1. Reúna cena, câmera, referências, ação, iluminação, destino e orçamento. Preserve originais. Confirme escala, eixos, taxa de quadros, duração, preparação antes da ação e exigências de tempo real.
2. Escolha névoa homogênea para profundidade uniforme, volumes procedurais para nuvens distantes ou simulação de gás para fumaça, vapor, poeira e chamas que interagem com o movimento. Defina onde a silhueta do personagem deve continuar legível.
3. Mapeie `plano | domínio | fonte | campos | vento | obstáculos | luz | critério de aceite`. Planeje densidade, temperatura simulada, flutuação, gravidade, turbulência e dissipação conforme a escala e o efeito visual. Diferencie parâmetros artísticos de medidas físicas.
4. Estime dimensões da grade pelo tamanho do voxel. Para uma grade densa, multiplique voxels por componentes e bytes por componente. Inclua buffers extras e meça memória, tempo por quadro e disco em uma amostra antes de extrapolar para volumes esparsos.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, execute simulações nem grave caches.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender Mantaflow, configure domínio Gas, fontes Flow e obstáculos Effector. No Houdini Pyro, confira campos de entrada, voxel e limites do domínio esparso. No Unreal, verifique o suporte a Niagara Fluids e selecione um modelo de gás 3D compatível com o destino.
2. Simule primeiro em baixa resolução. Ajuste velocidade inicial, vento e flutuação antes de adicionar turbulência e detalhes. Anime fontes e colisores com os personagens. Inspecione vazamentos, cortes nas bordas e instabilidade em movimentos rápidos. Revise margens e subpassos antes de aumentar a resolução.
3. Ligue densidade à absorção e ao espalhamento. Para chamas, confira os campos disponíveis e a faixa de temperatura antes de mapear emissão. Ajuste anisotropia, sombras e feixes de luz com exposição fixa. Confira se a emissão ilumina objetos próximos no motor escolhido e documente luzes auxiliares.
4. Para nuvens, combine formas amplas e detalhes menores sem perder escala. Para vapor e poeira, ajuste duração e dissipação à ação. Compare o efeito com e sem obstáculos, incluindo profundidade, contraste e oclusão junto ao rosto e às mãos.
5. Grave caches versionados quando suportados. Em OpenVDB, confira nomes, tipos, transformações, unidades e intervalos dos campos de densidade, temperatura e velocidade. Preserve os campos usados pelo material e pelo desfoque de movimento. Teste compressão ou redução de precisão em cópia e compare antes de descartar detalhes.
6. Reabra a sequência no destino e verifique início, meio, fim e trechos rápidos. Procure quadros ausentes, cintilação, faixas, ruído, mudanças de escala e perda de detalhes. Compare tempo, memória e tamanho em disco com a referência. Invalide caches afetados por mudanças na simulação.

## Entrega

Entregue cena editável, materiais, parâmetros, sementes, caches disponíveis, prévia e medições por plano. Registre versões, falhas e testes pendentes. Se faltar o simulador, identifique a prévia procedural e deixe explícito quais interações não foram verificadas.

### Exemplo

No Blender Cycles, aplique Principled Volume cinza (RGB linear 0,2 em cada canal) a um cubo sem superfície, com fundo branco e sem luz direta. Renderize em EXR com densidades 0, 0,3 e 1. Compare a média do canal vermelho no centro com câmera fixa. Espere queda progressiva nessa cena. O teste mede a resposta do material, sem validar a dinâmica dos gases.

## Skills relacionadas

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
