---
name: shell-scripting-and-automation
description: "Use when writing, reviewing, or hardening shell scripts (Bash, POSIX sh, PowerShell) for automation: safety, portability, quoting, error handling, idempotence, and testing. Use para escrever, revisar e reforçar scripts de shell (Bash, POSIX sh, PowerShell) em automações: segurança, portabilidade, aspas, tratamento de erros, idempotência e testes."
---

# Scripts de shell e automação

Esta skill trata de **scripts de shell** usados em automação, CI e operação. Ferramentas de linha de comando com contrato público ficam em `../cli-design-and-development/SKILL.md`, ambientes de desenvolvimento em `../reproducible-development-environments/SKILL.md`, WSL em `../windows-wsl-setup/SKILL.md`, pipelines em `../ci-cd-workflow-hardening/SKILL.md` e injeção em `../injection-and-ssrf-prevention/SKILL.md`. Se o script cresce em lógica, dados estruturados ou testes extensos, considere uma linguagem de programação.

## Parte 1 — Leitura e diagnóstico

1. Identifique o interpretador (Bash, `sh` POSIX, PowerShell), as versões e os sistemas alvo (Linux, macOS, Windows, Alpine/BusyBox, contêineres). Registre o que o script faz, com que permissões roda e se altera dados ou serviços.
2. Revise a robustez: `set -euo pipefail` entendendo suas limitações, tratamento explícito de erros e códigos de saída, limpeza com `trap`, uso de variáveis não definidas e comportamento com falhas em pipelines e substituições de comando.
3. Revise o uso de aspas e de entradas: variáveis e globs sem aspas, divisão de palavras, nomes com espaços ou que começam com `-`, injeção de comandos por `eval`, `sh -c` ou argumentos vindos do usuário, e arquivos temporários previsíveis (use `mktemp`).
4. Revise a segurança: segredos em argumentos de comando, no histórico ou em logs, `curl | sh` sem verificação, `PATH` não confiável, `sudo` desnecessário e permissões de arquivos criados. Veja `../secrets-and-credential-management/SKILL.md`.
5. Revise a portabilidade e a idempotência: recursos específicos de Bash em `sh`, diferenças entre GNU e BSD, fim de linha e codificação, e se rodar duas vezes é seguro (verificar antes de criar ou apagar).

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem executar o script nem alterar arquivos.

## Parte 2 — Implementação e validação

1. Rode o analisador estático da linguagem (por exemplo, ShellCheck e `shfmt` para shell, PSScriptAnalyzer para PowerShell) e corrija ou justifique cada aviso.
2. Escreva com aspas em todas as expansões, `--` antes de argumentos variáveis, validação de entradas, mensagens de erro claras em `stderr` e códigos de saída significativos. Dê suporte a um modo de simulação (`--dry-run`) para operações destrutivas.
3. Torne o script idempotente e seguro para reexecução, com limpeza por `trap` e arquivos temporários seguros.
4. Teste em um diretório isolado ou contêiner nos interpretadores e sistemas declarados, incluindo nomes com espaços e caracteres especiais, falha no meio, ausência de dependências e reexecução. Para testes automatizados, use uma ferramenta como Bats.
5. Integre a verificação ao CI e documente o uso, as dependências e os efeitos do script.

## Entrega

Entregue o script corrigido, o resultado dos analisadores e dos testes por sistema, as limitações conhecidas e o que ficou sem verificar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um script de limpeza usa `rm -rf $DIR/*` com `DIR` possivelmente vazio, use `"${DIR:?}"` com aspas, valide que o caminho está dentro do esperado, ofereça `--dry-run` e teste com um diretório de nome com espaços.

## Skills relacionadas

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) para automações que ligam vários sistemas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
