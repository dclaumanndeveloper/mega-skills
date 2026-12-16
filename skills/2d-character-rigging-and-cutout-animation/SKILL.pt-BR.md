---
name: 2d-character-rigging-and-cutout-animation
description: "Use when rigging layered 2D characters for cutout animation, setting pivots, mesh weights and deformers or building reusable motion libraries. Use para articular personagens 2D por recortes, separar ilustrações em camadas e configurar esqueletos, deformadores e ciclos reutilizáveis no Live2D, Spine, Moho ou Toon Boom Harmony."
---

# Rigging e animação de personagens 2D por recortes

## Parte 1 — Análise e planejamento

1. Reúna ilustração autorizada, ficha do personagem, vistas, roteiro e movimentos desejados. Confirme resolução, escala, taxa de quadros, destino e versão do editor. Preserve a arte original e identifique partes ausentes ou fundidas.
2. Examine proporções, silhueta, assimetrias e amplitude das articulações. Marque centros de rotação em ombros, cotovelos, quadris e joelhos. Planeje sobreposições para cobrir juntas e desenhos alternativos para giros que revelem partes ocultas.
3. Mapeie `ID da peça | camada | elemento pai | pivô | ordem visual | tipo de controle | limites`. Separe tronco, membros, mãos, olhos, sobrancelhas, bocas, mechas e acessórios conforme a ação. Diferencie peças rígidas, malhas deformáveis e trocas de desenho.
4. Defina pose neutra, expressões, apoios, ciclos e transições. Reserve canais para fala e piscadas. Verifique quais controles e deformações o formato final preserva. Registre as alternativas para recursos incompatíveis.

Em **modo somente leitura**, entregue o mapa de peças, plano de controles e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não recorte a arte, edite o projeto ou grave animações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Em cópia versionada, recorte as peças mantendo origem e alinhamento comuns. Complete áreas ocultas necessárias às poses. Remonte a pose neutra sobre o original e confira bordas, transparência, alinhamento e ordem das camadas.
2. Escolha o fluxo da ferramenta instalada. No Live2D Cubism, vincule ArtMeshes a deformadores de rotação e deformação por malha e defina parâmetros. No Spine, organize ossos, slots e anexos. No Moho, configure camadas de ossos e Smart Bones. No Harmony, use pegs, deformadores e substituições de desenhos.
3. Organize a hierarquia a partir da raiz e teste cada pivô isoladamente. Onde houver suporte, use cinemática direta (FK) para gestos livres e inversa (IK) para contatos. Iguale a pose ao trocar de controle. Evite aplicar duas vezes a transformação do elemento pai.
4. Concentre vértices nas dobras. Em malhas com pesos, normalize as influências e limite-as às peças vizinhas. Teste poses extremas e combinações intermediárias. Corrija buracos, perda de volume e inversões com ajustes de malha, poses corretivas ou desenhos alternativos.
5. Anime expressões, mãos e mudanças de profundidade com parâmetros e trocas de desenho. Aplique atraso e amortecimento a cabelos, roupas e acessórios mantendo as raízes presas. Confira se o movimento secundário preserva a leitura do rosto e dos gestos.
6. Versione poses e clipes em biblioteca com IDs de controles, duração, pose inicial e final e dependências. Reutilize um clipe em outro plano. Confira emendas de ciclos, contatos, máscaras, ordem visual e retorno à pose neutra. Reabra a exportação no destino e compare com a animação editável.

## Entrega

Entregue arte em camadas, rig editável, mapa de controles, biblioteca de movimentos e verificações por destino. Informe limitações e testes pendentes. Sem editor compatível, entregue o plano de montagem e identifique os ativos que ainda precisam ser criados.

### Exemplo

Para um aceno reutilizável, fixe o pivô do braço no ombro, dobre o cotovelo e atrase o punho. Ao passar a mão diante do rosto, confira a ordem das camadas. Aplique o aceno em outro plano e verifique se a expressão facial existente foi preservada.

Para criar cenários em camadas com paralaxe e movimento ambiental próprio, use [2d-background-and-multiplane-animation](../2d-background-and-multiplane-animation/SKILL.md).

## Skills relacionadas

- [traditional-2d-frame-by-frame-animation](../traditional-2d-frame-by-frame-animation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
