---
name: nodejs-runtime-and-streams
description: "Use when developing or debugging Node.js runtime code: event loop, promises, AbortController and AbortSignal, Node streams and pipeline, backpressure, incremental file processing, resource cleanup, graceful shutdown, open handles and memory leaks. Use para desenvolver ou diagnosticar código no runtime Node.js: event loop, promises, AbortController e AbortSignal, streams Node e pipeline, backpressure, processamento incremental de arquivos, liberação de recursos, encerramento seguro, handles abertos e vazamentos de memória."
---

# Runtime Node.js e streams

Use esta skill para comportamento específico do runtime Node em aplicações e bibliotecas. Para contratos TypeScript em compilação use [typescript-strict-typing](../typescript-strict-typing/SKILL.md); para criação de frameworks use [javascript-framework-creation](../javascript-framework-creation/SKILL.md); para desenho de protocolos WebSocket ou SSE use [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique versão Node real, matriz de runtimes suportados, modo de pacote/módulos (ESM ou CommonJS), pontos de entrada e executor de testes. Reproduza no mesmo runtime; diferencie erros de import/build de falhas assíncronas em execução. Confira APIs de runtime na versão mínima suportada sem extrapolar a instalação Node local.
2. Mapeie trabalho no event loop, I/O, timers, callbacks intensivos de CPU e operações de thread pool nativo/de bibliotecas. Localize filesystem síncrono, parsing JSON longo, Promise.all ilimitado, promises desacompanhadas e callbacks que nunca encerram. Identifique o responsável por socket, stream, timer, listener e worker.
3. Para streams, identifique modo de bytes ou objetos, fronteiras de chunks, codificação, velocidades de origem e destino, buffers, propriedade do destino e propagação de erros. Defina cancelamento, prazo, saída parcial e semântica de commit antes de implementar. Nem highWaterMark nem stream sozinho garante limite fixo de memória total.
4. Em pedidos de revisão mantenha **modo somente leitura** e registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Indique caminhos reproduzidos e limites de runtime/recursos.

## Parte 2 — Implementação e validação

1. Prefira APIs que podem ser aguardadas e assegure que o responsável trate rejeições. Limite concorrência e trabalho admitido; use I/O assíncrono, transfira trabalho de CPU medido a pool limitado apropriado e não dependa de worker threads para I/O comum. Use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md) para paralelismo de CPU.
2. Use pipeline de `node:stream/promises` para fluxos finitos cujos streams pertencem à operação; deixe-o propagar backpressure, erros e encerramento. Em escrita manual aguarde drain se write retornar false, trate fechamento/erros do destino e não acumule chunks pendentes sem limite. Ajuste limites de object-mode e byte-mode; evite concatenar entrada inteira ou presumir que cada chunk é um caractere ou registro completo. Use decodificação/enquadramento incremental e limite tamanho de registros e expansão de dados não confiáveis.
3. Propague AbortSignal do chamador pelas APIs de I/O e pipeline compatíveis; verifique sinais já abortados e remova listeners/timers próprios. Componha prazos e cancelamento quando suportado. Destrua streams próprios e aguarde encerramento; não presuma que abort interrompe trabalho alheio ou desfaz efeito externo já confirmado. Não reutilize streams com falha nem destrua recursos compartilhados sem ownership.
4. Para saídas em arquivo, prepare em diretório privado no filesystem do destino, confirme fechamento bem-sucedido e indique fronteira de publicação. Escolha semântica explícita de substituir ou não, preserve destinos existentes em falhas, aguarde limpeza, diferencie falha de limpeza após commit de ausência de commit e considere capacidade do filesystem e recuperação após crash. Não confunda visibilidade de rename/link com persistência durável.
5. Ao encerrar serviço, interrompa admissão, drene dentro do orçamento definido, aborte trabalho próprio remanescente conforme apropriado, feche servidor, pools de banco, timers, handles e workers e reporte limpeza incompleta. Não use process.exit para mascarar vazamentos. Diferencie heap, RSS, buffers externos e atraso do event loop; colete perfis e evidências de recursos antes de alterar concorrência ou limites de memória. Use [application-profiling](../application-profiling/SKILL.md) para aprofundar.
6. Teste saída real de pipeline com decodificação/hash independente, estágios lentos ou com falha quando relevantes, cancelamento antes e durante execução, limpeza, operações repetidas ou simultâneas e estado de falha previsível. Teste versões Node suportadas e SOs nativos; meça memória e vazão em cargas representativas antes de afirmar limites. Para sobrecarga de rede use [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md).

## Referência executável

Na pasta scripts desta skill rode `node --test gzip-file.test.mjs` com Node 22 ou 24. O exemplo ESM sem dependências externas expõe gzipFile e gzipFrom; transfere arquivo por gzip até staging privado e publica com hard link sem substituição. Os testes comprimem e decodificam por streaming um arquivo binário de 16 MiB com SHA-256 equivalente; exercitam origens ausentes/com falha, cancelamento antes e durante execução, preservação de destino existente e mesmo caminho, publicação simultânea e limpeza do diretório. O filesystem deve permitir hard links (a matriz CI Linux/Windows verifica runners nativos); filesystems incompatíveis falham em vez de sobrescrever. Não se comprova rede, publicação de pacote, política de recursos produtiva, limite rígido de memória ou durabilidade após crash.

## Entrega

Entregue mudanças de código/runtime, contratos de ownership e falha, versões/plataformas suportadas, comandos reproduzíveis de testes e benchmarks, resultados e limites. Em revisão ou auditoria completa entregue `.md` e `.pdf` seguindo [project-review-router](../project-review-router/SKILL.md). Confira os dois arquivos e reporte falhas.

### Exemplo

Um serviço Node precisa compactar upload grande demais para armazenar em buffer. Passe o read stream por gzip até destino temporário usando pipeline e AbortSignal. Publique apenas no sucesso sem sobrescrever arquivo existente. Verifique bytes decodificados contra o hash original, cancele pipeline em execução e confira fechamento dos streams e remoção de temporários. Dispute dois escritores pelo mesmo destino e confirme que apenas um publica.

## Skills relacionadas

- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md)
- [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md)
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)
- [application-profiling](../application-profiling/SKILL.md)

Em instalação parcial, aplique verificações mínimas equivalentes, renderize Markdown da revisão localmente com resumo, evidências, severidade, ações e limites e registre pendências.
