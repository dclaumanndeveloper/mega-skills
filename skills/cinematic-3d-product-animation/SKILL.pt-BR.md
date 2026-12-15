---
name: cinematic-3d-product-animation
description: "Use when creating cinematic 3D product animations, 360-degree turntables, exploded views or animated product features for e-commerce and ads. Use para animação cinematográfica de produtos 3D, rotação de 360 graus, vista explodida, montagem e apresentação de funcionalidades para lojas virtuais e campanhas."
---

# Animação cinematográfica de produtos 3D

## Parte 1 — Análise e planejamento

1. Identifique produto, variante, público, objetivo, canais, duração e entregas. Reúna fotos de vários ângulos, medidas, modelo 3D ou CAD, ficha técnica, arte do rótulo e permissões de uso. Preserve os originais.
2. Compare silhueta, proporções, cores e peças com as referências. Registre dimensões confirmadas, superfícies inferidas e dúvidas. Vincule cada função à evidência fornecida. Se o interior for desconhecido, mantenha a apresentação externa.
3. Consulte o perfil da marca quando disponível. Defina direção artística, paleta, fundo, materiais, iluminação e posição da marca. Escolha vistas que revelem o acabamento sem deformar o produto nem esconder informações obrigatórias.
4. Crie um storyboard em `plano | tempo | detalhe ou função | evidência | movimento | câmera | luz | texto`. Reserve tempo para leitura, destaque um diferencial por plano e encerre com uma vista estável. Planeje enquadramentos específicos para cada proporção.

Em **modo somente leitura**, entregue diagnóstico, storyboard e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, anime ou renderize.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Criação e validação

1. Importe o modelo em uma cópia ou modele pelas medidas e vistas disponíveis. Confira escala, normais, espessuras e chanfros. Separe peças móveis, nomeie componentes e ajuste hierarquia, eixos e pivôs. Compare vistas ortográficas com as referências.
2. Configure materiais PBR, escala das texturas e mapeamento UV. Aplique a arte aprovada sem recriar letras. Use fontes de luz amplas, cartões de reflexão e sombras de contato. Confira cor, transparência e legibilidade do rótulo com exposição controlada.
3. Para rotação contínua, fixe o eixo e use velocidade angular constante. Em N quadros, amostre 360° × i/N para i de 0 a N−1. Confira a passagem do último ao primeiro quadro sem duplicar a pose inicial. Para planos de detalhe, anime câmera, foco e aceleração sem perder o ponto de interesse.
4. Para vista explodida, salve as transformações de repouso e afaste grupos em eixos coerentes com o encaixe documentado. Escalone movimentos para manter peças visíveis. Na remontagem, confira posições, rotações e ausência de interseções indevidas. Mostre funções apenas dentro dos limites comprovados.
5. Revise uma prévia em movimento e quadros críticos. Procure cintilação, reflexos que apaguem detalhes, deformações, rótulos espelhados e mudanças de variante. Compare o produto remontado com o original e corrija antes da renderização final.
6. Confirme as especificações atuais da loja, YouTube, Reels ou TikTok conforme solicitado. Ajuste câmera, textos e margens seguras por destino. Exporte apenas os formatos pedidos e confira duração, resolução, cor, ritmo e leitura no dispositivo de destino. Não publique sem autorização.

## Entrega

Entregue storyboard, projeto editável com dependências autorizadas, versões solicitadas e registro de validação por canal. Informe aproximações, recursos ausentes e verificações pendentes. Se não houver renderizador, identifique o que ficou apenas planejado.

### Exemplo

Para conferir um giro de 4 s a 30 fps, use 120 quadros de 0° a 357° em passos de 3°. Verifique se o avanço até 0° mantém o mesmo passo e se o logotipo permanece legível na vista frontal.

Para criar e validar materiais PBR reutilizáveis e seus mapas, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

Para transformar a intenção do plano em trajetórias, foco e controles de câmera 3D, use [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md).

Para planejar as fontes de luz da cena 3D e conferir a continuidade entre planos, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Skills relacionadas

- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
