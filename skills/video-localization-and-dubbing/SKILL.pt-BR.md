---
name: video-localization-and-dubbing
description: "Use when localizing a video with translated captions or dubbed audio tracks. Use ao traduzir legendas e produzir ou revisar dublagem para outros idiomas."
---

# Localização de vídeos com legendas e dublagem

Para entregar filmes e séries em pacotes IMF a distribuidoras de streaming, use [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md).

Para substituir falas comprometidas no idioma original em sessão de estúdio, use [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md).

Para preparar a trilha internacional de música e efeitos para dublagem, use [music-and-effects-international-mixing](../music-and-effects-international-mixing/SKILL.md).

Para tradução em tempo real com canais de interpretação simultânea, use [live-translation-and-simultaneous-interpretation](../live-translation-and-simultaneous-interpretation/SKILL.md).

Para comparar traduções entre documentos e revisar terminologia com MQM, use [translation-quality-and-terminology-audit](../translation-quality-and-terminology-audit/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique o vídeo mestre, a transcrição, as trilhas disponíveis e os requisitos de cada idioma, público e canal de destino. Registre a duração, a taxa de quadros e as especificações de legendas e áudio.
2. Revise a transcrição com marcações de tempo e falantes. Monte um glossário com nomes, termos técnicos e pronúncias. Marque textos em tela, referências culturais e trechos que precisam de adaptação.
3. Defina critérios para fidelidade, legibilidade, sincronismo e volume. Para dublagem, confirme os direitos de uso das vozes e identifique se há trilhas separadas de música e efeitos. Para pedidos de diagnóstico, entregue o mapa por idioma e os pontos que exigem revisão.

## Parte 2 — Implementação e validação

1. Traduza por segmento com contexto da cena e preserve a intenção, o registro e os dados verificáveis. Revise nomes, números e termos do glossário. Use texto próprio para legenda e dublagem quando as restrições de leitura e fala forem diferentes.
2. Para legendas, exporte SRT ou WebVTT conforme o destino. Ajuste segmentação, quebras, duração e posição quando houver texto em tela. Confira sincronismo e legibilidade no player de destino.
3. Para dublagem, grave ou sintetize a fala com vozes autorizadas. Se houver clonagem, confirme a autorização para a finalidade e idiomas previstos. Ajuste pausas e duração por cena, revise pronúncia e preserve a relação entre diálogo, música e efeitos na mixagem.
4. Revise o início, o meio e o fim e confira logo após cortes, alterações de ritmo e falas sobrepostas. Confira as trilhas e legendas selecionáveis no arquivo final, se aplicável. Peça revisão por falante fluente quando a validação de qualidade depender dela e registre os idiomas ainda pendentes.
5. Entregue as legendas, as faixas de áudio e as versões de vídeo solicitadas, com identificação de idioma e resultados da revisão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um tutorial em português, traduza as legendas respeitando o tempo de leitura, grave ou gere a dublagem em outro idioma com sincronia e revise a terminologia com um falante nativo.

Para animar a boca e as expressões de personagens a partir da fala, use [ai-lip-sync-and-facial-animation](../ai-lip-sync-and-facial-animation/SKILL.md).

## Skills relacionadas

- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) para transcrição e sincronização da fonte.
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md) quando houver clonagem autorizada.
- [professional-video-editing](../professional-video-editing/SKILL.md) para edição e conferência da exportação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
