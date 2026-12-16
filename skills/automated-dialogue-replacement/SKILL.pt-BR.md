---
name: automated-dialogue-replacement
description: "Use for automated dialogue replacement (ADR), spotting damaged production dialogue, cueing studio retakes and matching lip sync and room acoustics to picture. Use para regravar falas em estúdio no idioma original, preparar sessões de ADR e sincronizar diálogos substituídos com a imagem e a acústica da cena."
---

# Regravação de diálogos em estúdio (ADR)

## Parte 1 — Análise e planejamento

1. Identifique a versão do corte, timecode inicial, taxa de quadros, convenção drop-frame, taxa de amostragem e texto aprovado. Reúna áudio guia, faixas isoladas, boletim de som e ambiência da locação. Sinalize divergências entre o roteiro e a fala gravada.
2. Escute cada trecho com e sem imagem. Marque ruído, distorção, falhas e palavras ininteligíveis. Compare boom, lapelas, reservas e tomadas alternativas. Priorize o som direto recuperável e justifique cada substituição. Se houver apenas uma mixagem final, avalie o risco de perder outras vozes, música e efeitos.
3. Monte a ficha `ID | versão | cena | personagem | entrada | saída | texto aprovado | motivo | prioridade | estado`. Registre pausas, respirações, sílabas tônicas, emoção, intensidade, posição da boca e movimentos visíveis. Marque falas fora de quadro.
4. Agrupe falas por intérprete e contexto dramático. Selecione uma referência limpa da mesma cena para comparar distância do microfone, timbre, ruído de fundo e reverberação. Planeje margens antes e depois de cada trecho e um sinal de entrada para o intérprete.

Em **modo somente leitura**, grave apenas relatórios. Não grave ou sintetize vozes nem altere a sessão. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Regravação e validação

1. Duplique a sessão e preserve o áudio original em faixa separada. Prepare ciclos de reprodução com imagem, fala guia e três sinais de contagem no retorno do intérprete. Confira latência e evite gravar os sinais na tomada.
2. Grave variações de ritmo, entonação e esforço com o intérprete. Identifique cada tomada pelo ID da fala. Para voz sintética solicitada, confirme autorização específica para voz, texto e uso com authorized-voice-cloning. Sem autorização, mantenha a síntese pendente. Identifique os trechos sintéticos.
3. Selecione a interpretação pelo sentido e pela naturalidade no contexto. Alinhe ataques, fechamentos labiais, pausas e fim de frase à imagem. Ajuste a duração localmente preservando o tom. Se a voz perder naturalidade, escolha outra tomada ou solicite nova gravação.
4. Substitua apenas o intervalo necessário. Faça transições curtas, preserve respirações e mantenha a ambiência contínua. Ajuste nível, equalização, reflexões iniciais e cauda de reverberação conforme a perspectiva da cena. Confira se a voz anterior continua audível em outros canais.
5. Compare original e substituição em níveis equivalentes, isoladamente e na mixagem. Revise os movimentos labiais quadro a quadro e em velocidade normal. Confira inteligibilidade, atuação, sincronismo, ruído e emendas. Se o corte mudar, remapeie os tempos antes de validar novamente.
6. Exporte as falas secas e processadas conforme solicitado, com origem temporal comum. Reimporte e confira alinhamento, duração e canais. Registre tomada escolhida e pendências por ID. Sem imagem, não confirme sincronismo labial. Sem gravação disponível, entregue a ficha e o plano da sessão.

## Entrega

Entregue a ficha XLSX com falas, tomadas e validações e o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, versão, evidências, severidade, ações e limites. Confira arquivos e IDs e informe falhas de geração.

### Exemplo

Uma buzina cobre a última palavra de uma frase. Grave a frase inteira para manter a intenção, substitua apenas o final se a emenda funcionar e confira a continuidade do ruído da rua.

## Skills relacionadas

- [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
