---
name: sports-broadcast-and-commentary-production
description: "Use when producing live sports broadcasts with play-by-play commentary, sports data APIs, scoreboards, game clocks, instant replays and highlights. Use para produzir transmissões esportivas com narração ao vivo, APIs de dados esportivos, placar, cronômetro, replays e melhores momentos."
---

# Produção e narração de transmissões esportivas

## Parte 1 — Análise e planejamento

1. Confirme modalidade, regulamento da competição, fases, pontuação, desempates, pausas e autoridade que homologa o resultado. Identifique a fonte oficial do relógio ou do progresso por volta, set ou mapa.
2. Pesquise equipes, atletas, escalações, pronúncias e estatísticas com fonte e data. Separe previsões de dados confirmados. Verifique direitos por canal, território e janela para sinal, dados, voz, replays e cortes.
3. Mapeie câmeras, áudio ambiente e comunicação interna. Atribua direção, narração, comentários, operação de placar e replay. Prepare pautas de pré-jogo, intervalos e pós-jogo com espaços para resultados confirmados.
4. Defina uma referência temporal comum, atraso máximo entre imagem, áudio e gráficos, prazo de validade dos dados e responsável por correções manuais. Planeje operação sem API ou sem locução automática.

Em **modo somente leitura**, preserve gravações, serviços e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Integre a API autorizada em ambiente de teste. Normalize partida, ID do evento, revisão, sequência, instante de origem, fase, participante, valor e estado. Ignore duplicatas e revisões antigas. Se faltar uma sequência, reconcilie com o registro oficial antes de avançar.
2. Derive placar, cronômetro e gráficos da mesma versão dos dados. Respeite paradas e reinícios do relógio. Meça a diferença entre o instante do lance e o vídeo recebido. Atrase as atualizações até o quadro correspondente para evitar antecipar o lance.
3. Gere narração por IA a partir de eventos verificados, com voz licenciada ou clonada com autorização específica. Revise pronúncias, identifique lances em análise e descarte falas atrasadas ou canceladas. Permita interrupção imediata pelo narrador humano.
4. Em perda de dados, sinalize a última atualização, suspenda extrapolações e ofereça controle manual. Na reconexão, compare o estado oficial com alterações locais antes de devolver o controle à automação.
5. Marque automaticamente trechos antes e depois do lance em gravação contínua. Selecione o ângulo, identifique o replay e retorne ao vivo antes da retomada. Gere melhores momentos com contexto e tempos de origem. Reavalie cortes após anulações.
6. Teste duplicatas, inversão de ordem, pausa, desconexão e anulação. Verifique se cada lance conta uma única vez e se a correção alcança gráficos, fila de voz e cortes. Corrija no ar informações já narradas. Confira sincronismo na saída e resultado final com a súmula.

## Entrega

Entregue pautas, mapa de câmeras, integração e gráficos configurados, registro de eventos e correções, replays e cortes autorizados. Documente desvios medidos, testes simulados e pendências. Não transmita nem publique sem autorização.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos.

### Exemplo

Se a arbitragem anular um gol, reverta o placar uma vez, cancele a chamada pendente e identifique a anulação no replay.

## Skills relacionadas

- [live-streaming-production](../live-streaming-production/SKILL.md)
- [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md)
- [long-video-to-short-clips](../long-video-to-short-clips/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
