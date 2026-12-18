---
name: podcast-production-and-distribution
description: "Use when planning, producing, and distributing podcast episodes, including episode structure, show notes, chapters, RSS feed setup, hosting, and release checks. Use para planejar, produzir e distribuir episódios de podcast: estrutura, show notes, capítulos, feed RSS, hospedagem e verificações de publicação."
---

# Produção e distribuição de podcasts

Esta skill trata do **ciclo do episódio e do feed**. O tratamento de áudio fica em `../audio-cleanup-and-mixing/SKILL.md`, a transcrição em `../audio-transcription-and-validation/SKILL.md` e o fluxo de vídeo em `../professional-video-editing/SKILL.md`.

Para pesquisar o convidado e montar o roteiro de perguntas, use [interview-research-and-production](../interview-research-and-production/SKILL.md).

Para criar trilha original, ambientes ou Foley, use [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md).

Para dramatizar uma história com elenco e cenas narradas pelo som, use [audio-drama-and-fiction-production](../audio-drama-and-fiction-production/SKILL.md).

Para programar uma emissora de rádio com transmissão contínua, use [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md).

Para distribuir publicações editoriais por RSS, Atom, JSON Feed e WebSub, use [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o formato do programa, o público, a periodicidade, a duração e a voz editorial. Registre a estrutura do episódio (abertura, blocos, chamadas e encerramento), o uso de convidados, patrocínios e música, e quem aprova cada etapa.
2. Verifique direitos e consentimentos: autorização de convidados para gravação e publicação, licenças de música e efeitos, citações de terceiros e dados pessoais mencionados. Registre as restrições antes da edição, conforme `../media-asset-and-rights-management/SKILL.md`.
3. Levante a infraestrutura existente: hospedagem, feed RSS, diretórios onde o programa aparece, arte da capa, metadados, estatísticas e processo de publicação. Identifique episódios com metadados incompletos, áudio fora de padrão e feed com erros.

Em **modo somente leitura**, entregue a matriz `episódio ou feed | requisito | estado | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Roteirize o episódio com os pontos principais, perguntas e chamadas, e grave com microfone adequado, ambiente tratado e arquivos locais por participante quando a gravação for remota. Trate e mixe o áudio com `../audio-cleanup-and-mixing/SKILL.md` e confira a sonoridade e o volume consistentes entre episódios.
2. Produza os materiais do episódio: título, descrição e show notes com links verificados, capítulos com marcações de tempo e a transcrição revisada com `../audio-transcription-and-validation/SKILL.md`, que melhora a acessibilidade e a busca. Evite alegações sem fonte e confira citações com `../script-fact-checking-and-source-verification/SKILL.md`.
3. Exporte o áudio no formato e na taxa de bits recomendados, com metadados incorporados e arte da capa nas dimensões exigidas. Hospede em um serviço que gere o feed RSS válido, com GUID estável por episódio, data, duração, tipo do arquivo e categorias corretos, e nunca altere o GUID de episódios já publicados.
4. Valide o feed antes de publicar: o formato do RSS, a reprodução em alguns aplicativos e diretórios, o tamanho e o tipo dos arquivos, a arte, os capítulos e as legendas. Envie o programa aos diretórios exigidos e confirme o aparecimento. Proteja as credenciais da hospedagem e use acesso mínimo.
5. Publique conforme o calendário e meça o desempenho: downloads, retenção por trecho e origem do tráfego, respeitando a privacidade dos ouvintes. Use os resultados para ajustar duração, estrutura e pauta, e mantenha um registro dos episódios, dos direitos e das aprovações. Para divulgação em redes, use `../social-content-publishing/SKILL.md`.

## Entrega

Entregue o episódio finalizado, os metadados e os show notes, a transcrição, o feed validado, o registro de direitos e as métricas iniciais. Registre diretórios e aplicativos ainda não verificados. Publicar em nome de terceiros exige autorização.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um episódio com convidado, confirme a autorização de publicação, trate o áudio, gere capítulos e a transcrição revisada, publique no serviço de hospedagem com GUID novo, valide o feed e confira o aparecimento no diretório principal.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
