---
name: radio-and-web-radio-production
description: "Use when programming a radio station or automating 24/7 web radio with music rotation, live handoffs and silence detection using AzuraCast, Liquidsoap or Icecast. Use para produzir programas de rádio, montar grade de web rádio 24 horas, automatizar playlists, locução, entradas ao vivo e contingência contra silêncio."
---

# Produção de rádio e programação de web rádios

Para sincronizar narração esportiva, placar e replays, use [sports-broadcast-and-commentary-production](../sports-broadcast-and-commentary-production/SKILL.md).

## Parte 1 — Análise e planejamento

1. Defina identidade sonora, público, idiomas, território, fuso e canais de distribuição. Inventarie acervo, estúdio, automação, servidor, versões e pontos de escuta.
2. Confira direitos de execução e transmissão de músicas, gravações, publicidade e vozes por canal, território e vigência. Bloqueie itens sem comprovação, inclusive na reserva. Registre pendências para o responsável.
3. Monte a grade semanal e detalhe cada hora por início, duração, categoria, fonte, prioridade e flexibilidade. Distribua músicas, jornalismo, vinhetas, programas ao vivo e intervalos comerciais. Desconte sobreposições e reserve preenchimentos para chegar aos horários fixos.
4. Defina separação mínima entre artistas e faixas, validade das notícias, frequência dos anúncios e limites de silêncio e recuperação. Identifique quem assume a operação em caso de falha.

Em **modo somente leitura**, preserve grade, serviços e arquivos. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Produza roteiros, chamadas, vinhetas e boletins com fontes e prazo de validade. Agende locuções gravadas ou sintetizadas. Antes de clonar voz, confirme autorização para a emissora, finalidade e período. Revise pronúncia, horário e contexto antes de liberar.
2. Meça sonoridade integrada e pico verdadeiro. Ajuste ganhos ao padrão da emissora, marque entradas e saídas e automatize transições sem cortar falas. Confira o áudio após codificação.
3. Em homologação, configure playlists e horários no AzuraCast ou programe a seleção no Liquidsoap. Use um único agendador. Configure a saída para o ponto de montagem do Icecast com formato, taxa de bits e metadados compatíveis. Mantenha credenciais fora dos arquivos entregues.
4. Priorize o estúdio ao vivo autorizado, depois a grade automática e por último uma reserva local licenciada em repetição. Em silêncio prolongado, alerte e troque a fonte. Exija estabilidade antes de retornar à grade atual sem repetir anúncios vencidos.
5. Simule 24 horas, virada do dia e mudanças de fuso aplicáveis. Compare grade prevista e execução por ID e horário. Teste fila vazia, arquivo inválido, silêncio, queda do estúdio e recuperação. Se o servidor cair, valide o caminho alternativo de distribuição separadamente.
6. Monitore de fora da emissora conexão, áudio decodificado, silêncio e tempo de recuperação. Registre disponibilidade, ouvintes simultâneos e horas de escuta agregadas. Distinga reconexões de pessoas únicas. Teste alertas e restauração da configuração anterior.

## Entrega

Entregue grade, roteiros, playlists, mapa de direitos, configurações sem segredos, registro de execução, métricas e procedimento de contingência. Separe resultados simulados, medições e testes pendentes. Não coloque a emissora no ar sem autorização.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os dois arquivos.

### Exemplo

Se o apresentador se desconectar antes do boletim, use uma faixa de duração ajustável e entre no boletim no horário previsto. Confira a transição no retorno do ouvinte.

## Skills relacionadas

- [podcast-production-and-distribution](../podcast-production-and-distribution/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
