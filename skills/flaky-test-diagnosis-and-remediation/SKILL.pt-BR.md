---
name: flaky-test-diagnosis-and-remediation
description: "Use when diagnosing or fixing intermittent unit, integration, or browser end-to-end tests (e.g. flaky test, intermittent failures, fails only in CI, passes on rerun). Use ao diagnosticar e corrigir testes intermitentes no ambiente local ou no CI (p. ex.: teste instável, falhas intermitentes, falha só no CI, passa ao reexecutar)."
---

# Diagnóstico e correção de testes intermitentes

## Parte 1 — Leitura e planejamento

1. Leia os relatórios do runner, os logs e os artefatos do CI. Compare execuções que passam e falham no mesmo commit. Registre o teste, a tentativa, o comando, a seed, a ordem, o paralelismo e as versões relevantes.
2. Reproduza no ambiente de teste variando um fator por vez. Compare o teste isolado com a suíte, execução serial com paralela e, para testes no navegador, os navegadores e configurações que apresentaram falhas.
3. Investigue compartilhamento de estado, relógio, aleatoriedade, corridas, dependências externas e diferenças de ambiente. Classifique a causa provável entre código da aplicação, teste e infraestrutura e registre a evidência disponível.
4. Entregue um relatório com passos de reprodução, frequência observada e correções priorizadas. Para pedidos de revisão, encerre nesta etapa.

Em **modo somente leitura**, entregue testes intermitentes, causas prováveis e evidências de reprodução no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

1. Em testes unitários, isole estado global e restaure mocks, timers e alterações de ambiente. Controle relógio ou aleatoriedade quando fizerem parte do cenário. Em testes de integração, isole registros e recursos por execução e espere a prontidão real das dependências.
2. Em testes de ponta a ponta, isole sessão e dados por teste. Use seletores estáveis e espere condições observáveis da interface ou de contratos do sistema. Capture logs, rastros ou screenshots nas falhas com dados sensíveis protegidos.
3. Corrija a causa demonstrada e preserve as asserções que cobrem o comportamento. Quando a origem estiver na aplicação ou infraestrutura, ajuste o componente responsável. Use retentativas para diagnóstico e reporte o resultado da primeira tentativa separadamente.
4. Execute o cenário isolado, a suíte relevante e repetições em série e em paralelo nas condições em que a falha aparecia. Compare os resultados com a referência, indicando episódios observados e número de execuções. Registre condições que ficaram sem validação.
5. Entregue as alterações, a evidência anterior e posterior e os comandos de reprodução. Se houver isolamento temporário autorizado de um teste, registre responsável, prazo e condição de retorno à suíte.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um teste de integração falha uma vez em dez, rode-o em repetição registrando semente e ordem, encontre a dependência de tempo ou de estado compartilhado, corrija a causa e confirme com várias execuções.

## Skills relacionadas

- [automated-regression-testing](../automated-regression-testing/SKILL.md) para estruturar a suíte e as verificações de CI.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para alinhar ambientes e dependências.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
