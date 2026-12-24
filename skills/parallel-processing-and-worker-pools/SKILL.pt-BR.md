---
name: parallel-processing-and-worker-pools
description: "Use when parallelizing CPU-bound workloads with bounded local worker pools, sizing batches and benchmarking against serial execution. Use para implementar processamento paralelo local com pools de threads ou processos, limitar memória e comparar desempenho com a execução sequencial."
---

# Processamento paralelo e pools de workers

## Parte 1 — Análise e planejamento

1. Detecte linguagem, runtime, sistema, contêiner, réplicas e paralelismo interno das bibliotecas. Meça o caminho sequencial com entradas representativas. Separe custo de CPU, espera por I/O, alocação, cópias e serialização. Para filas duráveis e agendamentos, use scheduled-jobs-and-background-processing.
2. Identifique unidades independentes, dados compartilhados, ordem de saída, efeitos externos e redução dos resultados. Defina equivalência exata ou tolerância numérica justificada e registre limites de memória e latência.
3. Estime a capacidade de CPU por afinidade e cotas efetivas. Desconte do orçamento de memória o processo principal, filas, resultados e margem de segurança. Divida o restante pelo pico medido por worker. Respeite o menor limite, considere pools aninhados e mantenha o caminho sequencial quando não houver capacidade.
4. Compare tamanhos de lote e custos de transferência. Planeje limites de tarefas e bytes em trânsito, cancelamento, tempo máximo, recuperação e encerramento. Defina critérios de aceitação antes do benchmark.

Em **modo somente leitura**, preserve código e configurações e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Implemente na stack detectada. Em Node.js, reutilize Worker Threads. No navegador, use Web Workers e transfira buffers quando puder ceder a propriedade. Em Python, use multiprocessing ou ProcessPoolExecutor com funções serializáveis e entrada protegida por `__main__`.
2. Em Go, limite goroutines com canais e contexto. Em Rust, dimensione um pool Rayon. Em Java, configure ThreadPoolExecutor com fila limitada e política explícita de saturação. Evite multiplicar threads por requisição.
3. Atribua IDs e distribua lotes conforme vagas forem liberadas. Aplique contrapressão ao produtor, preserve a ordem quando exigida e envie resultados grandes para um destino incremental. Evite escrita concorrente em estado compartilhado.
4. Propague prazos e cancelamento. Interrompa novas submissões, cancele pendências e use pontos de parada cooperativos. Para limites rígidos, isole tarefas em processos supervisionados. Trate falhas do pool, limite tentativas a operações idempotentes e feche recursos mesmo após erro.
5. Monitore ocupação, fila, espera, duração p95, vazão, CPU, memória total, erros e cancelamentos. Teste saturação, entrada vazia, tarefas desiguais, ordem, exceções, prazo, recuperação e encerramento sem workers órfãos.
6. Compare os mesmos dados em série e em paralelo com repetições alternadas. Separe inicialização de operação aquecida. Verifique resultados antes de calcular ganho como tempo sequencial dividido pelo paralelo. Se houver regressão ou excesso de memória, ajuste lote e concorrência ou reverta para execução sequencial.

## Referência executável

Na pasta da skill, rode `python3 -B scripts/test_worker_pool.py` e `python3 -B scripts/worker_pool.py` quando disponíveis. O exemplo usa 16 tarefas sintéticas, dois processos e cinco rodadas com inicialização. Limita submissões a duas por worker e mantém resultados em memória. O prazo interrompe novas submissões e aguarda trabalhos já iniciados. Não use esse exemplo para tarefas que podem travar indefinidamente.

## Entrega

Entregue código, testes, configuração, métricas comparativas, limites e plano de reversão. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique os mesmos critérios e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Informe falhas e testes pendentes.

### Exemplo

Ao redimensionar imagens, compare arquivos pequenos e grandes. Se o custo de envio superar o processamento de miniaturas, mantenha esse grupo em série e processe as imagens maiores em lotes limitados.

## Skills relacionadas

- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md)
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
