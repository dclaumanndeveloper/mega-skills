---
name: fluid-and-water-simulation
description: "Use when simulating liquids, ocean waves, waterfalls, foam and splashes in 3D with Blender Mantaflow, Houdini FLIP or Unreal Niagara. Use para simulação de líquidos, ondas, rios, piscinas, cachoeiras, espuma e respingos em cenas 3D com interação entre água, personagens e objetos."
---

# Simulação de líquidos e efeitos aquáticos em 3D

## Parte 1 — Análise e planejamento

1. Reúna cena, câmera, referências, animação, destino e orçamento. Preserve originais. Confirme unidades, escala, gravidade, taxa de quadros, duração, preparação antes da ação e se a entrega exige tempo real.
2. Registre densidade, viscosidade, tensão superficial e temperatura de referência quando relevantes. Diferencie viscosidade dinâmica de cinemática e confira unidades e controles do motor. Documente aproximações quando a ferramenta não representar a propriedade física.
3. Para mar aberto distante, prefira ondas espectrais. Para rios rasos e ondulações de piscina sem quebra, avalie campos de altura. Para cachoeiras, mergulhos e grandes deslocamentos, escolha um domínio volumétrico local. Planeje a transição entre superfícies distantes e simulação próxima.
4. Mapeie `trecho | domínio | volume inicial | entradas e saídas | colisores | evento | critério de aceite`. Identifique paredes finas, movimentos rápidos e bordas abertas. Estime memória, tempo e cache com um trecho piloto. Dobrar a resolução nos três eixos de uma grade uniforme multiplica por oito o número de células.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, execute simulações ou grave caches.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender, use Ocean para ondas de superfície ou Mantaflow com domínio Liquid, fontes Flow e colisores Effector. No Houdini FLIP, configure separação de partículas e volumes de colisão. No Unreal, escolha um modelo Niagara Fluids compatível e confira limites de GPU e tempo por quadro.
2. Ajuste volume inicial, vazão, velocidade de emissão e drenagem. Alinhe a preparação com a animação corporal. Verifique geometria fechada, espessura dos obstáculos em relação à célula e velocidade dos colisores animados. Diferencie deslocamento do líquido por um objeto de forças de empuxo aplicadas ao objeto.
3. Simule em baixa resolução antes de refinar. Inspecione vazamentos, atravessamentos, instabilidade e perda de volume. Em tanque fechado compare volume inicial e final. Em sistema aberto desconte entradas e saídas acumuladas. Revise margens, resolução e subpassos em movimentos rápidos, variando um parâmetro por teste.
4. Gere espuma nas cristas e impactos, bolhas submersas e respingos em trajetórias coerentes. Ajuste emissão e vida útil à escala. Reconstrua e suavize a malha sem apagar lâminas finas. Confira costuras, continuidade temporal e contato com personagens.
5. Configure transmissão, reflexão, refração e absorção conforme o meio e a profundidade. Para água limpa no ar, use índice de refração próximo de 1,33 como ponto de partida. Confira normais, transparência, objetos submersos e aparência em ângulos rasantes.
6. Versione parâmetros, sementes, topologia, animação e intervalo. Grave dados antes de malhas e partículas dependentes quando o motor permitir. Invalide resultados afetados por mudanças. Reabra o cache, compare quadros de controle e meça tempo, memória e armazenamento. Reduza detalhes distantes após verificar a silhueta.

## Entrega

Entregue cena editável, configurações, caches aplicáveis, prévia, medições e limitações. Identifique quais interações e motores foram testados. Se o simulador falhar, registre a etapa, o erro e os resultados pendentes. Uma prévia de ondas não valida colisões volumétricas.

### Exemplo

No Blender 4.3.2, configure Ocean em modo Generate com resolução de prévia 8, tamanho espacial 50, vento 12 e semente 7. Compare as alturas dos vértices nos tempos 1, 2 e novamente 1. Confira se há movimento entre instantes e se o primeiro estado se repete.

Para gerar o relevo, os biomas e a distribuição de vegetação do cenário, use [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md).

## Skills relacionadas

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
