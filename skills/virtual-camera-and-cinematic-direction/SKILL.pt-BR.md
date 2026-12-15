---
name: virtual-camera-and-cinematic-direction
description: "Use when directing virtual cameras in 3D scenes, animating camera rigs, dolly zoom, focus pulls and subject tracking or correcting occlusions. Use para direção cinematográfica de câmeras virtuais 3D, trajetórias, enquadramento, foco dinâmico e prevenção de colisões no Blender, Unreal Sequencer ou Unity Cinemachine."
---

# Direção cinematográfica de câmeras virtuais 3D

## Parte 1 — Análise e planejamento

1. Leia roteiro, storyboard e corte de referência. Identifique o que o espectador deve perceber, a emoção pretendida e o instante da revelação. Confirme versão da cena, escala, eixos, quadros por segundo, proporções de entrega e animação dos alvos.
2. Mapeie `plano | quadros | sujeito | enquadramento inicial e final | trajetória | lente | foco | transição`. Marque eixo de ação, direção do olhar, espaço à frente do movimento e margens para textos. Justifique mudanças de lado entre planos.
3. Escolha posição e distância para obter a perspectiva desejada. Ajuste sensor, distância focal e recorte para compor a imagem. Planeje abertura, profundidade de campo, alvo de foco e desfoque de movimento. Verifique como cada formato altera o campo de visão.
4. Marque obstáculos fixos e móveis, superfícies transparentes, oclusões intencionais e limites de aproximação. Defina tolerâncias de desvio do alvo na tela, variação de tamanho, distância mínima e duração de perda de visibilidade.

Em **modo somente leitura**, entregue plano de câmera e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, crie quadros-chave ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. Separe controles de posição, orientação, lente e foco. No Blender, combine Follow Path, Track To e objeto de foco com eixos verificados. No Unreal Sequencer, vincule Cine Camera Actor e Camera Cuts. No Unity, confira a versão do Cinemachine, o alvo de acompanhamento, a mira e as transições do Brain.
2. Para pan e tilt, gire a câmera no pivô. Para dolly, desloque-a ao longo do eixo de visão. Use tracking para acompanhar o sujeito, crane para elevar ou baixar a câmera e orbit para contorná-lo. Ajuste curvas de aceleração e frenagem. Para velocidade constante em curvas, parametrize pela distância percorrida.
3. Para dolly zoom em perspectiva com sensor e recorte fixos, mantenha constante a razão entre distância focal e profundidade do sujeito no eixo óptico. Anime ambas em conjunto. Confira o tamanho projetado em quadros intermediários e ajuste se o sujeito mudar de pose.
4. Acompanhe um ponto estável do personagem ou objeto com amortecimento. Evite inversões de orientação e oscilações do horizonte. Anime a troca de foco entre alvos separadamente da mira. Confira nitidez e rastros nos movimentos rápidos e nas transições.
5. Varra o volume da câmera entre posições e confira os cantos do plano de corte próximo. Teste a linha de visão até vários pontos do sujeito. Para bloqueios imprevistos, ajuste o caminho ou a distância com retorno gradual. Preserve revelações planejadas e não atravesse paredes para recuperar o alvo.
6. Revise cada corte, trajetória e proporção em tempo real e quadro a quadro. Meça os desvios definidos no plano. Confira continuidade espacial, saltos de lente, perda de foco e colisões entre quadros-chave. Ao exportar, grave as restrições em curvas quando necessário e compare a câmera reimportada com a original.

## Entrega

Entregue plano por tomada, controles editáveis, curvas, configurações de lente e foco e registro das verificações. Informe motores não testados e desvios pendentes por intervalo. Se faltar a cena ou o motor, forneça parâmetros e instruções reproduzíveis e identifique o que não foi executado.

### Exemplo

Para manter o tamanho aparente de um alvo plano e frontal ao aproximar a câmera de 6 m para 3 m, reduza a distância focal de 50 mm para 25 mm. A 4,5 m, confira 37,5 mm e compare a altura do alvo em pixels.

Para planejar as fontes de luz da cena 3D e conferir a continuidade entre planos, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Skills relacionadas

- [animated-video-script-and-storyboard](../animated-video-script-and-storyboard/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [cinematic-3d-product-animation](../cinematic-3d-product-animation/SKILL.md)
- [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md)
- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
