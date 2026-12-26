---
name: python-development-and-typing
description: "Use when developing, reviewing or refactoring Python application code: type annotations, mypy or Pyright, Protocol and TypedDict, dataclasses, runtime validation, asyncio tasks and cancellation, context managers, Ruff, pytest and Python version compatibility. Use para desenvolver, revisar ou refatorar código Python: anotações de tipos, mypy ou Pyright, Protocol e TypedDict, dataclasses, validação em execução, tarefas asyncio e cancelamento, context managers, Ruff, pytest e compatibilidade entre versões."
---

# Desenvolvimento Python e tipagem

Use esta skill para desenvolvimento de aplicações e bibliotecas na linguagem Python. Para metadados, resolução de dependências, wheels e publicação, use [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md); para distribuição de trabalho intensivo de CPU use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md); para UI Qt e integração de event loop use [native-desktop-application-development](../native-desktop-application-development/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique implementações e versões Python suportadas, caminhos do interpretador/ambiente, fronteiras entre pacotes, dependências de execução, configuração de Ruff/linter, verificador de tipos e pytest. Rode testes e verificações existentes antes de editar; diferencie falhas de teste, diagnósticos estáticos e problemas de ambiente/importação. Preserve as ferramentas escolhidas no projeto salvo justificativa.
2. Mapeie fronteiras sem tipagem (JSON, ambiente, CLI, plugins, banco e SDKs externos) e contratos de execução. Identifique onde valores opcionais, parâmetros padrão mutáveis, decorators sem tipagem, stubs ausentes ou imports circulares causam incerteza. Diferencie ausência de null explícito e tipagem estática de validação em execução.
3. Mapeie ownership síncrono e assíncrono: quem cria o event loop, inicia e aguarda tarefas, possui recursos, fixa prazos e controla encerramento. Localize I/O bloqueante e trabalho de CPU no loop, submissões sem limite, tarefas desacompanhadas e cancelamentos suprimidos.
4. Decida versões e plataformas de teste, escopo de rigor e critérios de aceite. Em legado, adicione fronteiras tipadas gradualmente sem ocultar diagnósticos globalmente. Em **modo somente leitura**, entregue achados como `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Expresse contratos com retornos precisos, uniões, coleções modernas, dataclasses, Protocol, TypedDict ou tipos genéricos conforme úteis. Prefira interfaces de leitura para entradas que não sofrem mutação. Estreite dados desconhecidos com validação explícita e conversão tipada; anotações, casts e TypedDict não validam payloads em execução. Evite Any generalizado, casts injustificados, ignores globais, parâmetros padrão mutáveis e sintaxe mais nova que o interpretador mínimo.
2. Use mypy ou Pyright nas fronteiras tipadas e expanda verificação estrita quando viável. Inspecione stubs e imports ausentes em vez de desativar descoberta de namespaces inteiros. Explique supressões restritas; use Ruff (ou equivalente do projeto) para lint e formatação consistente, não como substituto de testes ou verificação de tipos.
3. Modele exceções esperadas explicitamente e preserve causas por encadeamento. Use context managers ou try/finally para arquivos, conexões e locks e async context managers para recursos assíncronos. Mantenha handlers restritos; não engula CancelledError nem faça fallback silencioso em falhas inesperadas.
4. Use concorrência estruturada (TaskGroup no Python 3.11+ ou equivalente do framework) para trabalhos relacionados. Decida entre falha rápida e sucesso parcial e trate ExceptionGroup deliberadamente. Limite tarefas admitidas e operações simultâneas, aplique prazos incluindo espera, aguarde cancelamento e limpeza concluídos e preserve o cancelamento do chamador. Timeout é cooperativo, não garantia de interrupção de threads bloqueantes ou subprocessos. Evite asyncio.run dentro de loop existente; use a integração do runtime que o possui.
5. Mantenha I/O bloqueante fora do event loop com bibliotecas async adequadas ou threads gerenciadas; meça cargas de CPU e use workers limitados quando aplicável. Não mantenha locks bloqueantes durante await; encaminhe diagnóstico de races e deadlocks para [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md).
6. Rode verificações estáticas em código produtivo e de testes; adicione testes de entrada validada, fluxo normal e negativo, liberação de recursos no sucesso/falha, timeout, cancelamento e encerramento de tarefas irmãs. Prefira eventos e invariantes observáveis a sleeps de temporização. Use fakes isolados para I/O externo e execute integrações reais quando declaradas. Valide versões mínima e demais suportadas em CI nativo e mantenha resolução reproduzível. Reporte combinações não executadas e diferencie cobertura de tipagem.

## Referência executável

Na pasta scripts desta skill, crie um ambiente Python 3.11 ou 3.12 limpo. Instale ferramentas de dev com `python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.txt`, depois `python -m ruff check .`, `python -m ruff format --check .`, `python -m mypy` e `python -m pytest`. O serviço de lotes finitos usa dependência async tipada, chaves externas validadas, resultados ordenados, TaskGroup, limite de concorrência e prazo cooperativo do lote. A suíte verifica limpeza em falhas e cancelamento do chamador, timeout, entrada malformada, limites de admissão e consumidor incompatível rejeitado pelo mypy. Código de execução usa somente biblioteca padrão; CI testa Linux e Windows. O exemplo não é framework web, fila ilimitada nem implementação de workers CPU.

## Entrega

Entregue código, configuração de tipo e lint, comandos reproduzíveis, matriz de comportamento e compatibilidade, resultados e riscos remanescentes. Em revisão ou auditoria completa, entregue `.md` e `.pdf` seguindo [project-review-router](../project-review-router/SKILL.md). Confira os dois arquivos e reporte falhas.

### Exemplo

Um serviço Python em segundo plano busca três valores de modo assíncrono. Dê à dependência interface callable tipada e valide chaves externas antes de agendar. Se uma busca falhar, cancele e aguarde as irmãs sem devolver resultados parciais. Verifique se a limpeza executa, o cancelamento do chamador é propagado, o limite é respeitado e uma função que retorna tipo errado falha na verificação estática.

## Skills relacionadas

- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md)
- [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md)
- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [application-error-handling](../application-error-handling/SKILL.md)
- [native-desktop-application-development](../native-desktop-application-development/SKILL.md)
- [property-based-testing](../property-based-testing/SKILL.md)

Em instalação parcial, aplique verificações mínimas equivalentes, renderize o Markdown da revisão localmente com resumo, evidências, severidade, ações e limites e registre pendências.
