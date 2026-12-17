---
name: fulldome-and-planetarium-production
description: "Use when producing fulldome films, planetarium shows, hemispherical Dome Master renders and astronomical simulations for domed theaters. Use para criar filmes Fulldome, sessões de planetário, projeções hemisféricas em cúpulas e simulações astronômicas com áudio espacial."
---

# Produção Fulldome para planetários e cúpulas

## Parte 1 — Análise e planejamento

1. Obtenha o perfil da sala e do servidor. Registre diâmetro, inclinação, arco coberto, orientação frontal, assentos, obstáculos e alto-falantes. Confirme projeção, campo angular, máscara, dimensões exatas, cadência, cor e formatos aceitos.
2. Planeje a narrativa por cena com duração, direção do foco, movimento, narração e referência sonora. Confira visibilidade dos elementos essenciais a partir do centro, laterais e fileiras extremas. Reserve tempo para o público mudar o olhar.
3. Para astronomia, documente fonte e versão das efemérides, local e altitude do observador, instante, escala de tempo, referencial, unidades e uso de refração. Diferencie simulação científica de ilustração e identifique mudanças de escala ou velocidade.
4. Renderize uma amostra representativa na resolução pretendida. Multiplique quadros por tempo e tamanho médios por quadro para estimar processamento e armazenamento. Meça a vazão de reprodução e preveja margem para cenas complexas e novas tentativas.

Em **modo somente leitura**, preserve cenas, mídias e servidor. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Crie uma cena 3D em escala com câmera no centro de referência da cúpula. Anime trajetórias com aceleração gradual e referências estáveis. Revise rotações, flashes e deslocamentos periféricos em prévia hemisférica.
2. Para Dome Master equidistante de 180°, use círculo inscrito em quadro quadrado. O eixo da cúpula ocupa o centro e direções a 90° ficam na borda. Para ângulo θ em graus a partir do eixo, use raio normalizado θ/90. Siga o perfil da sala para outras projeções.
3. Ao converter panoramas, reconstrua a direção de cada pixel do disco e amostre a fonte esférica pela orientação correspondente. Registre lacunas sem inventar cobertura. Teste grade angular, frente, esquerda, direita, centro e borda. Aplique inclinação uma única vez, na mídia ou no servidor.
4. Compare posições de astros em instantes de controle com uma referência independente, como JPL Horizons, sob as mesmas condições. Registre desvio angular e tolerância. Sinalize resultados não verificados.
5. Alinhe a frente da mixagem espacial com a imagem. Mapeie canais ou decodifique para o sistema da sala. Confira identificação de caixas, trajetórias sonoras, inteligibilidade e sincronismo no início, meio e fim.
6. Exporte o mestre em 4K, 8K ou acima conforme as dimensões homologadas. Preserve o mestre sem deformações específicas dos projetores. Verifique sequência, quadros faltantes, máscara, cor e reprodução contínua. Valide conforto e orientação em assentos distintos ou registre a validação presencial como pendente.

## Entrega

Entregue mestre, áudio, mapa de canais, manifesto técnico, fontes científicas, prévia e resultados por teste. Separe estimativas, simulação e medições na sala. Liste arquivos indisponíveis.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os dois arquivos.

### Exemplo

Em um mestre equidistante de 180°, uma marca a 45° do eixo deve aparecer na metade do raio. Se houver desvio, confira a projeção da lente antes de ajustar a cena.

## Skills relacionadas

- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [projection-mapping-and-immersive-visuals](../projection-mapping-and-immersive-visuals/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
