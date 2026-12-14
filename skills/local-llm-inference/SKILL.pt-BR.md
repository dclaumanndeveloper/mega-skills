---
name: local-llm-inference
description: "Use when running local language models offline on CPU or GPU with Ollama, llama.cpp or vLLM, selecting quantized weights or diagnosing VRAM exhaustion and slow inference. Use para rodar LLMs locais no computador ou servidor, dimensionar RAM e VRAM, escolher quantização e acelerar inferência offline."
---

# Inferência local de modelos de linguagem

## Parte 1 — Leitura e dimensionamento

1. Registre sistema operacional, arquitetura da CPU, RAM disponível, backend e driver da GPU, VRAM livre ou memória unificada, espaço em disco e cargas concorrentes. Identifique tarefa, comprimentos de entrada e saída, pico de requisições simultâneas, meta de latência e requisitos offline.
2. Confira licença, origem, revisão, tokenizador, modelo de conversa e formatos suportados. Avalie Ollama para gerenciar modelos locais, llama.cpp para GGUF e execução parcial na GPU e vLLM para atender requisições concorrentes em hardware compatível. Confirme o suporte na versão instalada.
3. Estime o tamanho dos pesos multiplicando o número de parâmetros pelos bits efetivos por peso e dividindo por oito. Reserve espaço para metadados da quantização, buffers, cache KV no contexto e concorrência desejados e sistema operacional. Conte memória compartilhada uma única vez. Informe as premissas e meça o pico antes de recomendar a configuração.
4. Em modo somente leitura, entregue a matriz de compatibilidade e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre antes de baixar arquivos, instalar ou alterar serviços.

## Parte 2 — Implementação e testes

1. Reutilize o ambiente existente ou isole as dependências. Fixe a versão do runtime e a revisão do modelo, confira a integridade dos artefatos com uma fonte confiável e mantenha desativada por padrão a execução de código remoto do modelo. Para uso offline, prepare os arquivos antes de desconectar.
2. Inicie o serviço em loopback com uma requisição e contexto limitado. Confira a identidade do modelo carregado, a distribuição real entre CPU e GPU, o formato de conversa e os tokens de parada. Teste uma solicitação curta pelo cliente da aplicação. Para tarefas exclusivamente locais, desative a alternativa em nuvem e teste a inferência com o tráfego externo bloqueado.
3. Compare prompts fixos com parâmetros de geração iguais. Separe tempo de carga inicial, latência até o primeiro token após aquecimento, tokens de saída por segundo, pico de RAM e VRAM e erros. Aumente contexto e concorrência gradualmente. Compare a qualidade em tarefas representativas antes de aceitar menor precisão ou configuração mais rápida.
4. Teste entradas longas, cancelamento, sobrecarga e reinício. Se faltar memória, reduza concorrência ou contexto dentro dos requisitos, ajuste a divisão entre CPU e GPU ou compare um modelo menor. Confirme a recuperação, restaure a configuração anterior se os critérios falharem e encerre serviços temporários.

## Entregáveis

Entregue comandos reproduzíveis, versões, identidade do modelo, medições comparadas às estimativas, impacto na qualidade e passos de reversão. Use [Observabilidade de LLMs](../llm-observability-and-cost-control/SKILL.md) para métricas contínuas. Em instalação parcial registre medições locais equivalentes e verificações pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente offline em GPU com 8 GiB, compare duas quantizações GGUF compatíveis com llama.cpp. Comece com 2.048 tokens e uma sessão, confira a carga real na GPU e teste o contexto exigido com duas sessões. Mantenha apenas uma configuração que caiba na memória e passe pelos mesmos critérios de qualidade.
