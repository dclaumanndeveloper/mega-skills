---
name: cli-design-and-development
description: "Use when creating or modernizing command-line tools for people, scripts, and agents. Use ao criar ou modernizar CLIs com contratos previsíveis e testes de instalação."
---

# Criação e modernização de CLIs

Para criar um gerador de projetos com npm create e templates configuráveis, use [framework-scaffolding-and-project-generators](../framework-scaffolding-and-project-generators/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Identifique as tarefas, os sistemas suportados, o modo de distribuição e os consumidores da CLI. Em projetos existentes, inventarie comandos, flags, configurações, formatos de saída e códigos de saída que scripts já usam.
2. Defina a hierarquia de comandos, os argumentos, os padrões e a precedência entre flags, variáveis de ambiente e arquivos de configuração. Planeje ajuda, exemplos e saídas legíveis para pessoas e máquinas.
3. Mapeie operações que alteram estado e defina as que precisam de confirmação ou de simulação. Para mudanças incompatíveis, documente o comportamento anterior, a transição e os consumidores afetados. Em pedidos de revisão, encerre com o diagnóstico e o plano.

## Parte 2 — Implementação e testes

1. Reutilize o parser e as interfaces existentes quando adequados. Em CLIs novas, implemente primeiro um fluxo completo. Em modernizações, preserve os contratos utilizados e trate alterações incompatíveis com aliases, descontinuação ou versão nova conforme o plano.
2. Implemente ajuda e validação de argumentos. Use stdout para o resultado e stderr para mensagens de diagnóstico. Quando oferecer JSON, mantenha uma estrutura estável e livre de prompts, cores e barras de progresso. Documente os códigos de saída.
3. Permita execução não interativa com parâmetros explícitos. Se uma informação necessária estiver ausente, retorne um erro acionável. Quando oferecer dry-run, informe efeitos previstos sem executá-los. Proteja credenciais e aplique as confirmações previstas nas operações com efeitos externos.
4. Empacote e teste a instalação a partir de um ambiente limpo. Execute os testes invocando a CLI real e cubra ajuda, entradas inválidas, saída JSON, códigos de saída, interrupção e falhas parciais pertinentes. Em modernizações, repita comandos usados por consumidores existentes.
5. Entregue a CLI, exemplos, instruções de migração quando aplicáveis e os resultados por plataforma. Registre as plataformas ou integrações que ficaram sem validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao criar uma CLI de deploy, defina comandos `deploy`, `status` e `rollback`, precedência entre flag, variável de ambiente e arquivo de configuração, saída legível por padrão e em JSON com `--json`, códigos de saída documentados, `--dry-run` para operações que alteram estado e testes de instalação em um ambiente limpo.

## Referência e skill relacionada

- [OpenAI Skills — CLI Creator](https://github.com/openai/skills/tree/main/skills/.curated/cli-creator) para desenho e implementação. Esta skill acrescenta modernização de contratos existentes e testes de instalação e automação.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para empacotamento e publicação.

## Skills relacionadas

- [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md) para escrever scripts de shell seguros.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
