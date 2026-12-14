---
name: realtime-voice-agents
description: "Use when building or reviewing real-time speech features: streaming speech-to-text, text-to-speech, and voice agents or phone bots with turn-taking, barge-in, and a latency budget (e.g. voice assistant, talk to the agent by voice, IVR replacement, dictation, the bot talks over the user). Use para construir ou revisar voz em tempo real: fala para texto em streaming, texto para fala e agentes de voz ou robôs de telefone com troca de turnos, interrupção e orçamento de latência (p. ex.: assistente por voz, falar com o agente, substituir URA, ditado, o robô fala por cima do usuário)."
---

# Agentes de voz em tempo real

Esta skill trata de **fala ao vivo**: áudio de entrada, texto, resposta e áudio de saída dentro de uma conversa. Use [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) para arquivos gravados e legendas, [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) para transporte de mídia entre pessoas, [conversational-assistant-design](../conversational-assistant-design/SKILL.md) para fluxos de diálogo e repasse e [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md) para vozes personalizadas.

## Parte 1 — Leitura e planejamento

1. Defina o caso de uso (assistente, ditado, robô de telefone, comandos no aplicativo), os idiomas e sotaques, o canal (navegador, celular, telefonia) e as ações que o agente pode executar. Registre o tempo-alvo entre o fim da fala do usuário e o primeiro áudio da resposta.
2. Escolha o pipeline: fala para texto em streaming, modelo de linguagem e texto para fala em etapas separadas, ou um modelo fala-para-fala do provedor. Compare precisão no seu próprio áudio, latência, custo por minuto, suporte a idiomas e termos do domínio, regras de retenção de dados e alternativas de contingência. Consulte a documentação atual de cada provedor.
3. Escolha o transporte: WebRTC ou WebSocket para navegador e aplicativo, SIP ou provedor de telefonia para chamadas. Registre formato e taxa de amostragem por trecho (áudio de telefone costuma ser 8 kHz) e planeje a reamostragem.
4. Planeje a troca de turnos: detecção de atividade de voz, regras de fim de turno, interrupção (o usuário fala e a reprodução para) e o que fazer com a resposta pela metade no histórico da conversa.
5. Defina um orçamento de latência por etapa (captura, rede, transcrição, primeiro token do modelo, primeiro trecho sintetizado, reprodução) e uma política para silêncio, ruído de fundo e pessoas falando ao mesmo tempo.

Em **modo somente leitura**, entregue a avaliação no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e deixe o projeto intacto.

## Parte 2 — Implementação e validação

1. Envie o áudio em blocos pequenos e use transcrições parciais para ações antecipadas somente quando forem seguras de reverter. Aguarde a transcrição final antes de qualquer ação com efeito colateral.
2. Envie a saída do modelo para a síntese frase a frase para que a reprodução comece cedo. Cancele a síntese e esvazie o áudio na fila quando houver interrupção e registre só o que foi realmente reproduzido.
3. Inclua vocabulário do domínio, nomes e formatos de número no reconhecedor. Repita em voz alta os valores críticos (valores, datas, identificadores, endereços) e exija confirmação explícita antes de pagamentos, exclusões ou outras ações irreversíveis. Ofereça teclado numérico ou texto como alternativa.
4. Trate falhas: tempo esgotado no provedor, conexão interrompida, ausência de fala, baixa confiança e mal-entendidos repetidos. Repita a pergunta uma ou duas vezes e então transfira para uma pessoa ou outro canal.
5. Informe que a pessoa fala com um sistema automatizado, avise sobre a gravação e obtenha consentimento quando exigido. Aplique prazos de retenção a áudio e transcrições, oculte dados pessoais nos logs e siga [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md).
6. Avalie com chamadas gravadas e ao vivo: taxa de erro de palavras no seu áudio, conclusão da tarefa, erros de fim de turno, tratamento de interrupções e latência p50 e p95 por etapa. Teste ruído, sotaques, redes ruins e chamadas longas. Acompanhe o custo por minuto.

## Entrega

Entregue o pipeline e a escolha de provedor com justificativa, o orçamento de latência com resultados medidos, as regras de turno e interrupção, os fluxos de confirmação e contingência, as decisões de consentimento e retenção e o conjunto de avaliação com resultados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um robô de agendamento de clínica por telefone, envie áudio de 8 kHz ao reconhecedor com o vocabulário dos nomes dos médicos, inicie a síntese na primeira frase, pare a reprodução quando o cliente interromper, repita data e hora antes de agendar e transfira para a recepção após duas tentativas sem sucesso. Meça o p95 do tempo até o primeiro áudio em chamadas reais antes do lançamento.

## Skills relacionadas

- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) para áudio gravado e legendas.
- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) para transporte de mídia em tempo real e travessia de rede.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) para o desenho do diálogo e o repasse a uma pessoa.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) para rastrear latência e custo das chamadas ao modelo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
