---
name: rigid-body-and-fracture-simulation
description: "Use when simulating rigid bodies, collisions, stacking, articulated props or procedural fracture in 3D animation. Use para simular corpos rígidos, quedas, empilhamento, articulações e fragmentação de objetos virtuais no Blender Bullet, Houdini RBD ou Unreal Chaos."
---

# Corpos rígidos, colisões e fragmentação em 3D

## Parte 1 — Análise e planejamento

1. Reúna cena, referências, câmera, animação, destino e orçamento. Preserve originais. Confirme escala, unidades, gravidade, taxa de quadros e intervalo. Marque quedas, rotações, contatos, rupturas e repouso esperados na linha do tempo.
2. Mapeie `objeto | material | volume | massa | centro de massa | atrito | restituição | colisor`. Para sólidos homogêneos fechados, estime massa por densidade × volume com unidades coerentes. Para peças ocas, considere só o volume do material. Registre aproximações artísticas.
3. Classifique corpos estáticos, animados e dinâmicos. Inspecione normais, escala, origens, concavidades e sobreposições iniciais. Desenhe as ligações entre peças, identificando pivôs, eixos, limites de movimento e juntas que podem se romper.
4. Defina tolerâncias de penetração, deriva e repouso conforme a escala e o enquadramento. Planeje um piloto com o contato mais rápido e o maior empilhamento. Estime custo por quadro, memória e cache conforme corpos ativos, fragmentos e restrições.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, fragmente malhas, execute simulações ou grave caches.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender Bullet, configure Rigid Body World e corpos ativos ou passivos. No Houdini, use peças com nomes estáveis, restrições e RBD Bullet Solver. No Unreal Chaos, confira Geometry Collections, agrupamentos e eventos de ruptura. Verifique recursos da versão instalada.
2. Prefira colisores primitivos ou convexos. Para concavidades móveis, combine formas convexas. Ajuste margens à espessura e confira a transição de animação para física sem saltos de posição ou velocidade. Teste queda, quique, rotação e empilhamento antes de adicionar detalhes.
3. Gere fragmentos procedurais em cópia com semente registrada. Para vidro virtual, varie células radiais ao redor do contato. Para madeira, alongue lascas na direção das fibras. Para cerâmica, use peças irregulares. Feche faces internas, preserve materiais e confira se a soma das massas corresponde à peça original.
4. Agrupe fragmentos e conecte vizinhos com juntas rompíveis. Para mecanismos, alinhe pivôs e eixos de dobradiças ou controles deslizantes. Teste os limites e compare com uma junta de controle sob a mesma animação. Evite restrições redundantes e colisões conflitantes entre peças ligadas.
5. Para atravessamentos rápidos, revise espessura, subpassos e detecção contínua quando disponível. Para pilhas instáveis, examine massas, margens e iterações do solucionador. Altere um parâmetro por vez. Meça penetração, deriva, momento da ruptura e custo antes e depois.
6. Simplifique colisores distantes e permita repouso de peças estabilizadas. Grave cache versionado com geometria, parâmetros, sementes e intervalo. Invalide resultados após mudanças relevantes. Compare posições e rotações ao reproduzir o cache, inclusive nos contatos e cortes.

## Entrega

Entregue cena editável, colisores, peças, mapa de juntas, cache disponível, prévia e medições. Registre versões, limitações e testes pendentes. Se faltar o motor, entregue o plano e identifique o que não foi simulado. Restrinja conclusões à animação virtual.

### Exemplo

No Blender 4.3.2, solte dois cubos ativos de 1 m com centros em Z = 2 e 3,5 m sobre piso passivo em Z = 0. Use colisores de caixa, restituição zero, 24 fps, 20 subpassos e 20 iterações. Simule 120 quadros. Nos últimos 24, confira centros a 0,5 e 1,5 m com tolerância de 1 cm. Compare as alturas com a reprodução do cache.

## Skills relacionadas

- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md)
- [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
