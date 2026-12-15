---
name: character-keyframe-animation
description: "Use when creating original 3D character keyframe animation, pose-to-pose acting, walk and run cycles, jumps or FK/IK transitions from a script. Use para animar personagens 3D por quadros-chave, criar atuação corporal, ciclos de caminhada e corrida, saltos e transições entre cinemática direta e inversa."
---

# Animação de personagens 3D por quadros-chave

## Parte 1 — Análise e planejamento

1. Leia roteiro, storyboard e falas. Identifique objetivos e mudanças de intenção. Traduza emoções em postura, olhar, gestos e pausas. Planeje poses originais mesmo sem gravação de referência.
2. Confirme escala, taxa de quadros, duração, câmera e limites articulares. Mapeie controles da raiz, pelve, coluna, mãos, pés e seletores FK/IK. Defina deslocamento pela raiz ou ciclo no lugar. Reserve os canais faciais já animados.
3. Registre `quadros | intenção | pose principal | intermediária | apoio | centro de massa | controle | critério de aceite`. Marque contatos, impulsos e recuperação. Confira equilíbrio sobre a base de apoio em poses estáticas.
4. Aplique os 12 princípios conforme o estilo. Planeje encenação, apelo visual e solidez das poses. Escolha entre animação direta e pose a pose. Defina antecipação, ritmo, aceleração e desaceleração, arcos, compressão e alongamento, exagero, ação secundária e continuidade com sobreposição.

Em **modo somente leitura**, entregue mapa de poses e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere o rig, grave chaves ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia versionada. No Blender, separe ações e ajuste curvas no Graph Editor. No Maya, use camadas de animação e o Graph Editor. No Unreal, vincule o Control Rig ao personagem no Sequencer. Confira os recursos da versão instalada.
2. Marque poses principais com interpolação em degraus. Comece pela raiz, pelve e tronco. Confira linha de ação, silhueta e intenção pela câmera final. Insira poses intermediárias para definir trajetória e espaçamento antes de suavizar as curvas.
3. Use FK para balanços livres e IK para apoios no chão ou em objetos. Antes de alternar, iguale as poses no espaço global, alinhe o controle de direção do joelho ou cotovelo e grave os controles e o seletor. Compare quadros vizinhos para detectar saltos.
4. Na caminhada, marque contato, descida, passagem e subida. Na corrida, inclua suspensão. No salto, separe preparação, impulso, voo, aterrissagem e recuperação. Fixe os apoios apenas durante o contato. Para ciclos no lugar, simule o avanço ao conferir deslizamento.
5. Refine curvas e arcos. Escalone o início e a parada de ombros, braços e mãos conforme a ação. Preserve impactos e pausas expressivas. Corrija inversões, rigidez, interseções e movimentos simultâneos sem motivação.
6. Revise em velocidade normal e quadro a quadro de frente, de perfil e pela câmera final. Meça a deriva dos apoios em relação à superfície. Repita ciclos por três voltas e confira pose, velocidade e deslocamento acumulado da raiz na emenda. Exclua a pose final duplicada da reprodução em ciclo.

## Entrega

Entregue mapa de poses, ações editáveis, intervalos dos clipes, convenção de movimento da raiz e verificações por trecho. Registre limitações e testes pendentes. Sem rig compatível, entregue o plano de chaves e identifique o que não foi animado.

### Exemplo

Para um personagem que hesita antes de sentar, sustente o olhar, desloque a pelve para trás e incline o tronco para equilibrar o peso. Confira se os pés permanecem apoiados até o contato com o assento e se o tronco se acomoda depois da pelve.

## Skills relacionadas

- [animated-video-script-and-storyboard](../animated-video-script-and-storyboard/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
