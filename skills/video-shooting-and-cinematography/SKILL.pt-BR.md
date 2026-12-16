---
name: video-shooting-and-cinematography
description: "Use when planning video shoots, directing cinematography, setting up smartphone or camera framing, lighting and microphones, or evaluating test footage before recording. Use para preparar filmagens, orientar direção de fotografia, configurar câmera ou celular, iluminação e microfones e avaliar gravações de teste."
---

# Direção de fotografia e preparação de gravações

Para filmagens panorâmicas de 180° ou 360° e reprodução em realidade virtual, use [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md).

Para animar objetos físicos e montar sequências fotográficas em stop motion, use [stop-motion-animation-production](../stop-motion-animation-production/SKILL.md).

Para condensar eventos reais em time-lapse ou hyperlapse, use [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md).

Para câmera lenta e rampas de velocidade sincronizadas com impactos, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

Para planejar diárias, ordens do dia e orçamento por cena, use [audiovisual-production-planning-and-budgeting](../audiovisual-production-planning-and-budgeting/SKILL.md).

Para registrar tomadas e conferir a continuidade do roteiro entre diárias, use [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md).

Para transferir cartões com verificação, preparar proxies e gerar diárias para revisão, use [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md).

Para planejar e monitorar a captação multicanal de som direto, use [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique o objetivo, roteiro, duração, canais, proporções de entrega, equipe e tempo disponível. Inventarie câmera ou celular, aplicativo, lentes, suportes, luzes, microfones, energia e armazenamento. Priorize o equipamento disponível e confirme quais controles o modelo e o aplicativo oferecem.
2. Analise fotos, planta e amostras autorizadas. Localize janelas, reflexos, fontes de luz, superfícies duras, fundo, circulação e possíveis ruídos. Separe observações de hipóteses. Uma foto sem escala não permite medir distâncias, níveis de áudio ou reverberação. Peça medidas ou um teste apenas quando necessários.
3. Defina a intenção visual de cada cena, o plano principal, detalhes de apoio, direção do olhar, eixo de ação e movimentos motivados. Consulte a [identidade visual](../brand-identity-and-content-design/SKILL.md) e, se disponível, aplique `formats.video` do `brand-profile.json` da marca ao cenário e à paleta.
4. Monte uma lista de tomadas com ID, objetivo, enquadramento, posição, movimento, áudio, duração e prioridade. Agrupe por montagem e marque referências de continuidade para objetos, figurino, luz e posição do apresentador.

Em **modo somente leitura**, entregue a análise e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Preserve os originais e não altere configurações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Configuração e execução assistida

1. Desenhe uma planta superior com legenda, posição e orientação da câmera, pessoa, fundo, luzes e microfone. Marque alturas e distâncias como medidas ou estimativas. Estabilize suportes, mantenha passagens livres e confira no visor o recorte de cada destino.
2. Escolha resolução e FPS conforme movimento, entrega, espaço e aquecimento. Para movimento natural, comece perto de 1/(2 × FPS) segundo. Sob iluminação de 50 Hz, teste 25 fps e 1/50 s. Em 60 Hz, teste 30 fps e 1/60 s. Confira faixas e cintilação com o LED na intensidade real. Se faltarem controles manuais, use os modos disponíveis e valide pela reprodução.
3. Posicione a luz principal lateralmente e um pouco acima dos olhos. Ajuste difusão, preenchimento e separação do fundo conforme o rosto e os reflexos. Equilibre temperaturas de cor e fixe o balanço de branco com referência neutra quando possível. Ajuste luz, abertura disponível e ISO para preservar detalhes nas altas luzes. Confira foco nos olhos durante todo o movimento.
4. Aproxime o microfone da voz sem atrito ou obstrução. Monitore com fones, teste a fala mais alta com margem antes da saturação e grave o som ambiente. Para áudio separado, registre uma palma visível e confira a sincronização no início e no fim.
5. Oriente um teste curto com silêncio, fala, gesto e movimento previstos. Se houver arquivo acessível, confira os metadados, examine quadros ampliados e reproduza imagem e som em velocidade normal. Registre por minutagem foco, exposição, cintilação, ruído, eco, sincronização e continuidade entre tomadas.
6. Priorize correções que exigem nova captação. Mude uma variável por vez, repita o trecho e compare nas mesmas condições. Sem acesso ao aparelho ou ao clipe, identifique os ajustes como recomendações e indique o que ainda precisa de validação.

## Entrega

Entregue em Markdown e PDF o guia técnico com planta, equipamentos, lista de tomadas, configurações por câmera, evidências antes e depois e checklist de gravação. Reabra os arquivos, confira legendas e tabelas e informe falhas de exportação. Encaminhe os arquivos preservados e as melhores tomadas para [edição](../professional-video-editing/SKILL.md).

### Exemplo

Para uma filmagem vertical com celular, tripé e um LED, comece com a câmera na altura dos olhos. Teste o reflexo nos óculos ao mover a luz. Se o áudio do celular estiver distante, aproxime o tripé e refaça o enquadramento. Planta ilustrativa sem escala:

```text
             Fundo
           Pessoa ↓
LED ↗                  Parede clara
           Celular ↑
        (microfone interno)
```

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
