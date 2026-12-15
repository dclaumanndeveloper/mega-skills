---
name: crowd-and-traffic-simulation
description: "Use when animating 3D crowds, pedestrians and urban traffic with agent navigation, group behavior, obstacle avoidance and traffic lights. Use para simular multidões, pedestres e tráfego urbano em cenas 3D com rotas, semáforos, comportamento coletivo e desvio de obstáculos."
---

# Simulação de multidões e tráfego urbano em 3D

## Parte 1 — Análise e planejamento

1. Reúna cenário, escala, duração, taxa de quadros, câmeras, época e plataforma. Defina fluxos por horário, densidade de pedestres por área, veículos por minuto e grupos visíveis. Separe metas artísticas de dados observados.
2. Extraia uma malha navegável para pedestres e um grafo dirigido de faixas para veículos. Confira calçadas, rampas, travessias, ciclovias, paradas, sentidos e conversões. Diferencie pontes de cruzamentos no mesmo nível. Verifique se cada origem alcança seu destino.
3. Mapeie `agente | origem | destino | dimensões | velocidade | grupo | prioridade | animação`. Planeje semáforos, áreas de conflito, tempo para desocupar a faixa e comportamento diante de bloqueios. Reserve espaço para filas sem sobrepor agentes na criação.
4. Escolha um piloto com travessia, mudança de sinal e obstáculo. Fixe sementes e passo de simulação. Defina limites de sobreposição, espera e custo por quadro. Meça o custo incremental por agente em lotes crescentes antes de estimar a escala máxima.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere o cenário nem execute o piloto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender, teste trajetórias e instâncias por script. No Houdini Crowds, configure agentes, estados e transições. No Unreal, confira MassEntity, Mass Crowd e ZoneGraph conforme versão e extensões disponíveis. Registre a ferramenta realmente usada.
2. Gere agentes com IDs estáveis e variações de aparência, ritmo e fase de passada. Calcule rotas no grafo com A* ou equivalente. Use vizinhança espacial para desvio local e recalcule rotas bloqueadas. Combine coesão de grupos com separação individual. Preserve espaço para quem circula em sentido contrário.
3. Alterne espera, caminhada, corrida e interação por estado. Ajuste a passada ao deslocamento e confira apoios. Para carros, ônibus, motos e bicicletas, modele dimensões, curvas, aceleração, frenagem, distância de seguimento e paradas por categoria.
4. Coordene sinais e prioridades por zona de conflito. Só libere o fluxo seguinte após a desocupação. Se houver atraso, mantenha a espera e registre a causa. Teste pedestre lento, fila que bloqueia a saída e desvio de obstáculo. Detecte impasses sem teletransportar agentes visíveis.
5. Use instâncias, níveis de detalhe (LOD) e atualização menos frequente para agentes distantes, mantendo a lógica de conflitos ativa. Aumente a população por etapas. Registre agentes ativos, memória, tempo por quadro e vazão. Só declare suporte a milhares após medir essa carga no destino.
6. Verifique trajetórias entre passos em movimentos rápidos, colisões, invasão de áreas restritas, sinais, tempo de espera e chegadas. Revise a prévia nas câmeras finais para detectar repetição, deslizamento e saltos de LOD. Reexecute com a mesma semente e compare eventos.

## Entrega

Entregue cena editável, rotas, parâmetros de agentes e sinais, sementes, prévia e métricas por carga. Informe casos reprovados, ferramentas ausentes e testes pendentes. Limite as conclusões à animação virtual.

### Exemplo

No Blender 4.3.2, execute `scripts/crossing_pilot.py` no editor de texto e selecione a cena Crossing pilot. Use cores de material e reproduza os quadros 1–288 a 24 fps. O piloto usa blocos e rotas fixas para quatro pedestres e dois carros. Confere ocupação, sobreposição por quadro e chegada. Não testa desvio autônomo.

## Skills relacionadas

- [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
