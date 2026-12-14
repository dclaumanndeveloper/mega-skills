---
name: game-development
description: "Use when designing, building, or reviewing games with engines such as Unity, Unreal, or Godot: game loop, architecture, assets, performance, input, save data, multiplayer, and playtesting. Use para projetar, construir ou revisar jogos com motores como Unity, Unreal ou Godot: game loop, arquitetura, assets, desempenho, entrada, dados salvos, multiplayer e playtests."
---

# Desenvolvimento de jogos

Esta skill trata de **jogos em motores como Unity, Unreal e Godot**. Profiling de servidores fica em `../application-profiling/SKILL.md`, tempo real na web em `../realtime-updates-and-streaming/SKILL.md`, prevenção de abuso de regras em `../business-flow-abuse-prevention/SKILL.md`, pagamentos em `../payment-checkout-integration/SKILL.md` e build e distribuição móvel em `../mobile-release-and-distribution/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o escopo: gênero, plataformas (PC, console, mobile, web), motor e versão, tamanho da equipe, orçamento de desempenho (taxa de quadros alvo) e o que a primeira versão jogável precisa mostrar.
2. Revise a arquitetura: separação entre lógica do jogo, apresentação e dados; uso de componentes e eventos em vez de dependências diretas; dados configuráveis (balanceamento fora do código); e organização de cenas e assets.
3. Revise o loop e o tempo: atualização com passo de tempo fixo para a física e variável para a renderização, independência de taxa de quadros, determinismo quando necessário e tratamento de pausa e de perda de foco.
4. Revise o desempenho: alocações por quadro e coletor de lixo, instanciação e pooling de objetos, draw calls, tamanho de texturas e de áudio, carregamento assíncrono e gargalos medidos em dispositivos alvo, não só no editor.
5. Revise entrada, salvamento e conteúdo: múltiplos dispositivos de entrada e remapeamento, versionamento e migração de dados salvos, recuperação de arquivos corrompidos e acessibilidade (legendas, contraste, daltonismo, controles alternativos).
6. Se houver multiplayer ou economia: modelo autoritativo no servidor, tolerância a latência, prevenção de trapaça e proteção de compras e moedas virtuais.

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Construa uma fatia vertical pequena e jogável primeiro, com o loop principal divertido, antes de ampliar conteúdo. Mantenha o projeto no controle de versão com suporte a arquivos grandes e o fluxo de merge de cenas e assets definido.
2. Implemente os sistemas com dados configuráveis, injeção do tempo e do gerador de números aleatórios (para testar) e testes automatizados da lógica pura, além de testes de modo de jogo quando o motor permitir.
3. Perfile nos dispositivos alvo e trate os gargalos medidos: pooling, redução de alocações, atlas de texturas, níveis de detalhe e carregamento em segundo plano. Defina orçamentos por quadro.
4. Em multiplayer, mantenha o estado autoritativo no servidor, valide toda entrada do cliente e teste com latência, perda de pacotes e desconexões.
5. Faça playtests regulares com pessoas fora da equipe, registre dificuldades e abandono, valide dados salvos entre versões e teste nas combinações de hardware e de resolução declaradas.

## Entrega

Entregue a arquitetura, a fatia jogável ou as correções, as medições de desempenho nos dispositivos, os testes, os achados de playtest e o que não foi verificado por plataforma.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um jogo mobile cai para 30 quadros por segundo em uma batalha, perfile em um dispositivo de entrada, identifique alocações a cada disparo, introduza um pool de projéteis e confirme que a taxa de quadros se mantém estável e sem picos de coleta de lixo.

## Skills relacionadas

- [web-canvas-and-3d-graphics](../web-canvas-and-3d-graphics/SKILL.md) para gráficos interativos na web fora de um motor de jogo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
