---
name: audio-transcription-and-validation
description: "Use when transcribing audio or video, validating searchable transcripts, or producing synchronized SRT and WebVTT captions. Use ao transcrever gravações e validar textos pesquisáveis ou legendas sincronizadas."
---

# Transcrição e validação de áudio

Para codificar relatos e analisar temas em entrevistas, grupos focais ou respostas abertas, use [qualitative-research-and-thematic-analysis](../qualitative-research-and-thematic-analysis/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique formatos, idioma, duração, qualidade sonora e destino do material. Defina se a entrega exige transcrição para leitura e busca, legendas sincronizadas ou os dois formatos.
2. Combine regras para trechos inaudíveis, vozes sobrepostas, rótulos de falantes e tratamento de nomes, números e vocabulário especializado. Verifique permissões de processamento e retenção antes de enviar gravações a um provedor.
3. Escolha amostras representativas e critérios de aceite para precisão textual, atribuição de falantes, marcações de tempo e legibilidade. Em pedidos de diagnóstico, entregue os achados e o plano.

## Parte 2 — Implementação e validação

1. Preserve o original e prepare uma cópia de trabalho mantendo a referência à linha do tempo. Se dividir a gravação, registre os deslocamentos dos segmentos e revise sobreposições para evitar lacunas ou duplicações.
2. Gere a transcrição e revise uma amostra contra o áudio. Confira nomes próprios, números, negações e trocas de falante. Use rótulos estáveis quando houver diarização e sinalize trechos incertos ou inaudíveis.
3. Para leitura e busca, organize o texto em blocos com referências de tempo e falante quando disponíveis. Preserve as marcações ao normalizar o texto e valide que cada resultado de busca aponta para o bloco correto.
4. Para vídeo, gere SRT ou WebVTT conforme o player de destino. Confira ordem, intervalos, duração, quebras e legibilidade. Reproduza trechos do início, meio e fim, incluindo cortes e falas sobrepostas, para detectar atraso ou deriva.
5. Teste com amostras ruidosas, múltiplos falantes e mudanças de idioma quando estiverem no escopo. Entregue os arquivos solicitados, resultados da revisão e intervalos que exigem conferência humana.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao transcrever uma entrevista, gere o texto, corrija nomes e termos técnicos a partir de um glossário, exporte as legendas em SRT e WebVTT e confirme a sincronia nos pontos de início, meio e fim.

## Referências e skills relacionadas

- [OpenAI Skills — Transcribe](https://github.com/openai/skills/tree/main/skills/.curated/transcribe) para transcrição e diarização.
- [professional-video-editing](../professional-video-editing/SKILL.md) para revisão das legendas na edição final.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) para reconhecimento de fala ao vivo, em streaming, e agentes de voz.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
