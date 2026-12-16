---
name: on-set-media-management-and-dailies
description: "Use for on-set DIT workflows, verified camera card offloads, production sound ingest, editorial proxies and synced dailies. Use para gestão de mídia no set, descarga verificada de cartões de câmera e gravadores, geração de proxies para montagem e preparação de diárias sincronizadas para revisão."
---

# Gestão de mídia no set e preparação de diárias (DIT)

Para reconstruir o corte aprovado com originais de câmera antes da finalização, use [video-conforming-and-online-finishing](../video-conforming-and-online-finishing/SKILL.md).

Para planejar e monitorar a captação multicanal de som direto, use [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confronte os cartões recebidos com os boletins de câmera e som. Registre diária, dispositivo, ID único do cartão, operador, horário e estado de recebimento. Confirme o encerramento da gravação e use acesso somente para leitura na origem.
2. Inspecione amostras com ffprobe ou ferramenta do fabricante. Registre contêiner, codec, resolução, cadência de captura e reprodução, timecode, perfil de cor, taxa de amostragem e canais. Identifique clipes divididos entre arquivos ou cartões e mídias ainda não recebidas.
3. Planeje ao menos duas cópias em dispositivos físicos independentes. Confira espaço livre por destino, incluindo derivados e temporários. Estime o tempo de cada etapa dividindo o volume pela vazão efetiva de cópia ou releitura. Considere interfaces compartilhadas e o prazo de entrega à montagem.
4. Defina pastas por projeto, diária, dispositivo e cartão. Preserve nomes, subpastas e arquivos auxiliares internos. Combine com a montagem os formatos de proxy, mapa de canais, critérios de sincronismo e LUT de visualização aprovada.

Em **modo somente leitura**, grave apenas relatórios, sem transferir mídias ou gerar derivados. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Transferência e validação

1. Gere fora da origem um manifesto por cartão com caminho relativo, tamanho e SHA-256 de cada arquivo. Automatize a cópia integral para pastas novas nos destinos autorizados. Registre início, fim, erros e interrupções por destino. Nunca sobrescreva lotes anteriores, apague ou formate cartões.
2. Releia cada destino e compare caminhos, contagens, bytes e hashes com o manifesto. Em divergência, marque a cópia como incompleta, preserve a origem e refaça os itens afetados em área separada. Revalide o lote inteiro. Mantenha o cartão pendente até cumprir a redundância e encaminhe a decisão de reutilização ao responsável.
3. Nas cópias verificadas, decodifique imagem e som com FFmpeg ou leitor compatível. Confira durações, lacunas, quadros ilegíveis e canais ausentes. Registre trechos verificados e formatos sem suporte. Hashes iguais confirmam a cópia, mas a gravação original pode conter defeitos.
4. Associe áudio e vídeo por tomada e timecode após conferir relógios, fps e convenção drop-frame. Sem referência confiável, alinhe o fechamento da claquete ao pico de áudio. Registre deslocamento e verifique deriva no início, meio e fim. Sinalize dúvidas e tomadas sem som intencional.
5. Gere proxies de edição em pasta separada com identificadores de origem, timecode, cadência, duração e canais compatíveis com a reconexão. Teste a troca entre proxy e original no editor. Preserve as faixas isoladas de áudio.
6. Crie cópias de revisão sincronizadas por cena e tomada. Aplique a LUT somente na visualização ou no derivado de revisão, conferindo a transformação de entrada para evitar conversão dupla. Identifique a LUT e confira reprodução, cor e sincronismo antes de entregar.

## Entrega

Entregue manifestos, mapa de reconexão, proxies e diárias solicitados. Gere XLSX com abas de cartões, cópias, clipes e pendências e relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os totais entre formatos e informe falhas e testes pendentes.

### Exemplo

A cópia A confere, mas falta um arquivo auxiliar na cópia B. Mantenha o cartão pendente, recupere o arquivo e confira novamente o manifesto completo de B.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
