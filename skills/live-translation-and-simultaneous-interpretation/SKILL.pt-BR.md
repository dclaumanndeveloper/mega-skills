---
name: live-translation-and-simultaneous-interpretation
description: "Use when providing live translation or simultaneous interpretation for multilingual events with selectable language channels, real-time translated captions and human interpreter handoffs. Use para tradução ao vivo e interpretação simultânea em eventos multilíngues com canais de idioma, legendas traduzidas em tempo real e revezamento de intérpretes."
---

# Tradução ao vivo e interpretação simultânea

Para produzir vídeos em Libras ou inserir uma janela de intérprete de língua de sinais, use [sign-language-video-production](../sign-language-video-production/SKILL.md).

## Parte 1 — Análise e planejamento

1. Levante idiomas e variantes por sentido de tradução, público, plataformas, dispositivos, duração, canais simultâneos e requisitos de acessibilidade. Mapeie perguntas da plateia e mudanças de idioma no palco.
2. Prepare com os intérpretes um glossário por idioma com nomes, pronúncias, siglas, termos técnicos, unidades e traduções aprovadas. Defina responsáveis, turnos, canal de coordenação e cobertura humana para trechos críticos.
3. Confirme autorização para processar voz, enviar dados a provedores, sintetizar fala e armazenar transcrições separadamente. Informe o público sobre automação. Minimize retenção e restrinja acesso. Sem autorização externa, utilize processamento local permitido ou intérpretes.
4. Registre `origem | destino | áudio original | intérprete ou IA | legenda | saída | reserva`. Dimensione banda, processamento, cotas e redundância com todos os canais ativos. Combine limites de atraso, erros críticos e gatilhos de intervenção por idioma.

Em **modo somente leitura**, preserve sinais, contas e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Em ensaio privado, isole o áudio original e exclua retornos traduzidos da entrada de reconhecimento. Envie aos intérpretes o original sem a própria voz. Monitore cada saída em um dispositivo de participante.
2. Reconheça a fala em fluxo contínuo. Identifique cada trecho por locutor, ID, revisão e tempo. Atualize hipóteses parciais na mesma legenda. Traduza com contexto e glossário. Sintetize apenas trechos estáveis, uma vez por ID, com voz licenciada ou clonada com autorização específica.
3. Sincronize legendas traduzidas com o vídeo recebido. Preserve números, negações e nomes. Sinalize trechos inaudíveis. Limite filas, descarte falas obsoletas e encaminhe erros já ouvidos para correção explícita pelo intérprete.
4. No Zoom ou Microsoft Teams, verifique licença, políticas, tipo de sessão e cliente antes de habilitar interpretação ou legendas. Confirme o método de entrada permitido. No OBS Studio, separe fontes e faixas e valide a distribuição no destino. Se o reprodutor não oferecer seleção, disponibilize saídas separadas identificadas por idioma.
5. Teste seleção, retorno ao original e reconexão como participante. Meça por idioma a mediana e o percentil 95 do tempo entre o fim do trecho original e a entrega da legenda estável ou do áudio correspondente, separadamente. Compare amostras com referência bilíngue e registre omissões, inversões e erros de termos por total de trechos avaliados.
6. Simule fala sobreposta, troca de idioma, queda do provedor e atraso excessivo. Confirme prontidão do intérprete, silencie a síntese, esvazie a fila e transfira o canal. Sem reserva, mantenha o original com aviso. Retome a automação em pausa combinada após validar a saída.

## Entrega

Entregue glossário, matriz de canais, configurações sem segredos, roteiro de contingência e resultados por idioma e dispositivo. Diferencie ensaios, medições e pendências. Não transmita nem grave sem autorização.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique os dois arquivos.

### Exemplo

Se apenas o canal em espanhol atrasar, transfira esse canal ao intérprete e confirme que os demais continuam sem interrupção.

## Skills relacionadas

- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [accessible-media-production](../accessible-media-production/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
