---
name: live-captioning-and-cart-production
description: "Use when producing same-language live captions, closed captions or CART for events and streams, correcting captions in real time and monitoring delay. Use para legendagem acessível ao vivo no idioma original, closed caption e CART em eventos e transmissões, com correção em tempo real e controle de atraso."
---

# Legendagem acessível ao vivo e CART

## Parte 1 — Análise e planejamento

1. Confirme idioma, público, duração, dispositivos e necessidades de pessoas surdas ou com deficiência auditiva. Distinga legendas selecionáveis, texto incorporado à imagem e serviço CART (Communication Access Realtime Translation) por profissional qualificado. Confirme qual modalidade atende ao pedido.
2. Reúna programação, slides, nomes autorizados, siglas, pronúncias e termos técnicos. Prepare o dicionário do legendista ou vocabulário do reconhecimento automático de fala. Combine marcações para falas simultâneas, sons relevantes e trechos inaudíveis.
3. Mapeie `origem de áudio | operador | método | destino | formato | reserva`. Inclua microfones da plateia e participantes remotos. Exclua comunicação interna. Verifique permissões para processamento externo, gravação e retenção de texto.
4. Defina metas de atraso, precisão, legibilidade e continuidade por saída. Combine turnos e critérios de intervenção com o legendista. Se houver exigência de CART humano, mantenha cobertura profissional também na contingência.

Em **modo somente leitura**, preserve configurações e sinais. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Em ensaio privado, envie áudio limpo ao profissional CART ou ao reconhecimento de fala com IA supervisionado. Teste perguntas remotas, ruído e sobreposição de falas. Confira o retorno no dispositivo do espectador.
2. Atribua ID, tempo e revisão a cada trecho. Substitua hipóteses parciais pelo mesmo ID antes da confirmação. Evite republicar frases e descarte revisões antigas. Corrija erros críticos já exibidos com uma mensagem explícita se o destino não permitir edição.
3. Identifique quem fala quando necessário e confirmado. Use rótulos neutros em caso de dúvida. Descreva sons essenciais entre colchetes. Preserve números, negações e termos técnicos. Quebre linhas por sentido e evite cobrir rostos, slides e janelas de Libras.
4. No OBS Studio e no YouTube Live, confirme o método de entrada aceito pela versão, conta e protocolo. Teste o envio por integração compatível. Use WebVTT segmentado quando o fluxo suportar ou CEA-608/708 com codificador e distribuição compatíveis. Valide idioma, seleção e acentos no receptor. Para CART em tela separada, teste também o acesso ao endereço restrito.
5. No reprodutor, meça a mediana e o percentil 95 do intervalo entre o fim da fala e a legenda estável correspondente. Em amostra com referência humana, calcule a taxa de erro de palavras por substituições, exclusões e inserções somadas e divididas pelo total de palavras de referência. Avalie separadamente falantes, sons, erros críticos e compreensão sem áudio.
6. Simule queda da conexão e atraso excessivo. Confirme a prontidão do substituto, encerre a entrada anterior e transfira a saída sem duplicar texto. Sinalize interrupções. Após o evento, revise a cópia autorizada contra a gravação, ajuste tempos à edição final e reabra o WebVTT ou SRT exportado.

## Entrega

Entregue glossário, mapa de sinais, instruções de acesso, plano de contingência, métricas e legendas revisadas autorizadas. Registre formatos indisponíveis e testes pendentes. Não transmita, grave ou divulgue sem autorização.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os dois arquivos.

### Exemplo

Se a legenda já exibida trocar quinze por cinquenta, confirme a fala e publique “Correção — quinze vagas” no canal afetado. Ajuste também o arquivo final.

## Skills relacionadas

- [accessible-media-production](../accessible-media-production/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [live-translation-and-simultaneous-interpretation](../live-translation-and-simultaneous-interpretation/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
