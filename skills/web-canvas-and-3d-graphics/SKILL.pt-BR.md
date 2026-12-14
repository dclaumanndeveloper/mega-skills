---
name: web-canvas-and-3d-graphics
description: "Use when building or reviewing 2D and 3D graphics in the browser with Canvas, WebGL, WebGPU, or libraries such as Three.js, including render loop, performance, memory, fallbacks, and accessibility (e.g. 3D scene lagging on phones, WebGL or Three.js rendering, canvas animation, GPU fallback). Use para construir ou revisar gráficos 2D e 3D no navegador com Canvas, WebGL, WebGPU ou bibliotecas como Three.js: loop de renderização, desempenho, memória, alternativas e acessibilidade (p. ex.: cena 3D travando no celular, renderização WebGL ou Three.js, animação em canvas, alternativa sem GPU)."
---

# Gráficos 2D e 3D na web (Canvas, WebGL e WebGPU)

Esta skill trata de **renderização interativa no navegador**. Jogos completos com motor ficam em [game-development](../game-development/SKILL.md), gráficos de dados e painéis em [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md), código nativo compilado para a web em [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) e métricas gerais de página em [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo (visualizador de produto, mapa, editor, simulação, efeito de fundo), o dispositivo mais fraco a suportar e a taxa de quadros alvo. Escolha a tecnologia pelo requisito: Canvas 2D para desenho simples, WebGL ou WebGPU para muitos objetos ou 3D, e uma biblioteca madura em vez de código de baixo nível quando possível.
2. Revise o loop de renderização: uso de `requestAnimationFrame`, pausa quando a aba está oculta, tempo baseado em delta e não em quadros, e redesenho só quando algo muda em cenas estáticas.
3. Revise o custo por quadro: número de chamadas de desenho, geometrias e materiais repetidos sem instanciação, alocações dentro do loop, tamanho de texturas, sombras e pós-processamento, e resolução do canvas em telas de alta densidade.
4. Revise recursos e memória: descarte explícito de geometrias, texturas e buffers na GPU, perda e restauração do contexto gráfico, carregamento progressivo de modelos e formatos comprimidos de textura e de malha.
5. Revise a entrada, a acessibilidade e a compatibilidade: mouse, toque e teclado, redução de movimento por preferência do usuário, alternativa textual ao conteúdo do canvas, alternativa quando não há suporte à GPU e compatibilidade entre navegadores.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Meça antes de otimizar com o perfilador do navegador e as ferramentas da biblioteca: tempo de CPU e de GPU por quadro, chamadas de desenho e memória. Corrija o gargalo medido, não o suspeito.
2. Reduza o trabalho: instancie objetos repetidos, funda geometrias estáticas, use níveis de detalhe, descarte o que está fora da câmera e limite a resolução e a taxa de quadros em dispositivos fracos.
3. Libere recursos ao desmontar componentes e trate a perda de contexto, mostrando estado de erro recuperável. Em aplicações com framework de interface, isole o loop do ciclo de renderização do framework.
4. Torne o conteúdo acessível: descrição e controles equivalentes fora do canvas, foco por teclado, respeito a `prefers-reduced-motion` e contraste de textos sobre a cena. Ofereça alternativa estática quando a GPU não estiver disponível.
5. Teste em dispositivos reais de entrada, com a aba em segundo plano, redimensionamento, troca de orientação, contexto perdido e cenas no tamanho máximo, e compare a taxa de quadros e a memória antes e depois.

## Entrega

Entregue a tecnologia escolhida com justificativa, as alterações, as medições antes e depois por dispositivo, o tratamento de recursos e de contexto, a alternativa acessível e as limitações de compatibilidade.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um visualizador 3D de produto que trava em celulares de entrada, meça os quadros, reduza as texturas e as chamadas de desenho com instanciação, limite a resolução em telas densas, descarte os recursos ao sair da página e ofereça uma imagem estática quando não houver suporte.

## Skills relacionadas

- [game-development](../game-development/SKILL.md) para jogos completos e fluxos de motor.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) para gráficos de dados e painéis.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) para cálculo pesado fora do JavaScript.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
