---
name: motion-capture-and-retargeting
description: "Use when extracting markerless motion capture from video, rigging 3D characters, retargeting mocap between skeletons or fixing foot sliding with inverse kinematics. Use para captura de movimento corporal, facial e das mãos por vídeo, rigging, transferência de animação entre esqueletos e correção de pés deslizantes com cinemática inversa."
---

# Captura de movimento e transferência entre esqueletos

## Parte 1 — Análise e planejamento

1. Identifique gravação, intérprete, personagem, ação, trechos e destino. Confirme autorização para capturar e reutilizar a atuação, inclusive rosto e mãos. Preserve os originais e restrinja acesso aos dados de pose. Confirme permissão antes de enviar material a terceiros.
2. Inspecione cadência, marcas de tempo, câmera, iluminação, desfoque, espelhamento e oclusões. Marque apoios, saltos, contatos com objetos e articulações fora do quadro. Planeje uma pose neutra e tomadas adicionais para mãos e rosto quando necessário.
3. Compare hierarquia, pose de repouso A ou T, eixos locais, lateralidade, unidades, proporções, controles faciais e limites articulares. Mapeie `osso de origem | alvo | correção de eixo | limite | controle | lacuna`. Defina se a raiz desloca o personagem ou se o ciclo fica no lugar.
4. Escolha estimador de pose por vídeo e ferramentas disponíveis. Registre as ambiguidades de profundidade da câmera única. Com várias vistas, calibre e sincronize antes de triangular. Defina tolerâncias de contato e duração para um trecho piloto.

Em **modo somente leitura**, entregue diagnóstico, mapa e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere o rig nem gere animações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Extraia pontos corporais, faciais e das mãos sem marcadores, conforme visibilidade e autorização. Registre confiança e tempo por ponto. Separe movimento da câmera e do corpo. Interpole apenas falhas breves sem cortes ou mudanças de contato. Marque trechos incertos para ajuste manual ou nova captura.
2. Em cópia no Blender ou equivalente, crie ou ajuste o esqueleto, posicione pivôs, vincule a malha e normalize pesos. Teste ombros, quadris, joelhos e dedos em poses extremas. Corrija deformações antes da transferência.
3. Alinhe as poses de referência. Converta rotações relativas ao repouso para os eixos locais do alvo, respeitando a hierarquia. Preserve comprimentos do alvo e ajuste deslocamento da raiz pela razão entre comprimentos de pernas. Mapeie expressões para controles faciais calibrados em pose neutra.
4. Suavize ruído sem apagar impactos. Durante apoios, fixe pés ou mãos com cinemática inversa (IK) no espaço do chão ou objeto. Oriente joelhos e cotovelos, ajuste a pelve para alvos inalcançáveis e suavize a entrada e a saída das restrições. Libere os pés em saltos.
5. Compare referência e animação de frente e de perfil. Meça desvio máximo do apoio em relação à âncora por intervalo. Verifique penetrações, inversões articulares, sincronismo de expressões e continuidade do ciclo. Corrija e repita os testes após gravar as restrições em quadros-chave.
6. Exporte FBX ou glTF conforme o importador e BVH para hierarquia e movimento sem malha ou expressões por morph targets. Reimporte em cena limpa. No Unity confira Avatar e Root Motion. No Unreal Engine confira IK Rig, IK Retargeter e raiz. Teste duração, eixos, escala, contatos e canais preservados no destino solicitado.

## Entrega

Entregue rig editável, mapa de ossos, clipes, prévia comparativa, parâmetros e medidas por contato. Indique canais inferidos, formatos incompletos e destinos não testados. Se faltar ferramenta ou material, registre o que ficou pendente sem declarar exportações inexistentes.

### Exemplo

Em um teste 2D de 31 quadros com pé fixo na origem, mova o quadril de −15 a +15 cm a 90 cm de altura. Transfira de uma perna de 50 + 50 cm para outra de 48 + 32 cm, escalando a trajetória por 0,8. Compare a distância do pé à origem ao copiar os ângulos e ao resolver a IK do alvo.

Para animar a boca e as expressões de personagens a partir da fala, use [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md).

Para simular o movimento de roupas, cabelos e pelos sobre o personagem animado, use [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md).

Para animar o fluxo de pedestres e veículos no cenário, use [crowd-and-traffic-simulation](../crowd-and-traffic-simulation/SKILL.md).

Para consolidar ativos em uma cena editável e validar a transferência entre ferramentas, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

Para criar atuação corporal original por quadros-chave a partir do roteiro, use [character-keyframe-animation](../character-keyframe-animation/SKILL.md).

## Skills relacionadas

- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
