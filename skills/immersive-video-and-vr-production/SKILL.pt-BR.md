---
name: immersive-video-and-vr-production
description: "Use when producing immersive VR180 or 360° video, stitching panoramas, aligning spatial audio or preparing playback for YouTube 360, Meta Quest and WebXR. Use para criar vídeos imersivos de 180° ou 360°, unir imagens panorâmicas, sincronizar áudio espacial e validar reprodução em realidade virtual."
---

# Produção de vídeos imersivos e realidade virtual

Para produzir um Dome Master hemisférico para planetários, use [fulldome-and-planetarium-production](../fulldome-and-planetarium-production/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique público, duração, material, câmera ou motor 3D, orçamento de renderização e dispositivos. Confirme se basta olhar ao redor de um ponto ou se o usuário precisa caminhar. Vídeo esférico convencional permite rotação. Deslocamento livre exige uma cena navegável ou outra representação espacial.
2. Escolha cobertura de 180° ou 360° e imagem mono ou estereoscópica. Consulte os requisitos atuais de cada reprodutor para projeção, disposição dos olhos, resolução, taxa de quadros, codec, áudio e metadados. Registre versões e limites de decodificação.
3. Construa o roteiro espacial em `tempo | posição e altura da câmera | direção inicial | ação | pista visual ou sonora | transição`. Reserve tempo para localizar a ação. Evite giros impostos, acelerações bruscas e inclinação do horizonte.
4. Marque em planta lentes, sobreposições, objetos próximos, microfones e equipe. Planeje um teste de paralaxe e oculte dados privados em todas as direções. Para ambientes virtuais, defina escala, luz, materiais e pontos de observação.

Em **modo somente leitura**, entregue o plano e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere arquivos nem inicie renderizações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Produção e validação

1. Na captura, preserve os originais, sincronize as lentes, calibre distorções e iguale exposição e cor. Una vistas sobrepostas por olho quando aplicável. Ajuste máscaras em movimento e confira duplicações, costuras, zênite e nadir.
2. Para produção sintética, modele ou importe ativos autorizados, ilumine e anime em escala coerente. Renderize uma amostra com câmera panorâmica compatível com a projeção. Para 360° monoscópico equiretangular completo use 2:1. Em estéreo, confira ordem dos olhos, disparidade vertical e conforto de profundidade.
3. Estabilize o horizonte e alinhe a direção de interesse entre cortes. Aplique a mesma rotação à cena sonora. Para Ambisonics confira ordem de canais e normalização do destino. Separe narração fixa de fontes no ambiente e teste localização ao girar a cabeça.
4. Exporte o perfil 4K ou 8K suportado pela fonte e pelo destino. Registre dimensões totais e por olho, taxa de quadros e ampliações. Insira metadados de projeção, estéreo e áudio conforme o formato e confira se sobreviveram à codificação.
5. Para YouTube 360°, valide o reconhecimento esférico após processamento se houver envio autorizado. No Meta Quest, teste no aplicativo e modelo previstos. Para WebXR, configure textura na esfera ou hemisfério, recorte por olho e entrada em sessão imersiva por ação do usuário em HTTPS. Ofereça visualização por arraste sem headset.
6. Reproduza o arquivo final nos destinos disponíveis. Confira frente, costas quando aplicável, polos, bordas, legendas, sincronismo e perda de quadros. Interrompa o teste se houver desconforto, revise movimento e disparidade e repita o trecho corrigido.

## Entrega

Entregue roteiro espacial, projeto editável, parâmetros de união ou renderização, faixas de áudio, arquivos gerados e matriz por dispositivo com evidências, falhas e testes pendentes. Se faltar equipamento, registre o limite da prévia plana e não declare validação em headset.

### Exemplo

Em uma visita virtual, mantenha a câmera parada na entrada. Use o som de uma fonte à direita para guiar o olhar. Ao virar para ela, confirme que o som passa ao centro e a imagem permanece estável.

Para reconstruir objetos ou ambientes a partir de várias vistas, use [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md).

Para gerar o relevo, os biomas e a distribuição de vegetação do cenário, use [procedural-terrain-and-environment-generation](../procedural-terrain-and-environment-generation/SKILL.md).

Para gerar ruas, quarteirões e edifícios sobre o relevo, use [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md).

Para modelar e mobiliar interiores a partir de plantas e medidas, use [architectural-visualization-and-interior-design](../architectural-visualization-and-interior-design/SKILL.md).

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
