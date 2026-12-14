---
name: ci-failure-diagnosis-and-remediation
description: "Use when diagnosing or fixing failed CI runs in GitHub Actions, GitLab CI, Azure Pipelines, or equivalent systems. Use ao investigar ou corrigir falhas em pipelines de integração contínua."
---

# Diagnóstico e correção de falhas no CI

## Parte 1 — Leitura e diagnóstico

1. Identifique provedor, commit, branch, evento, execução e variante da matriz. No GitHub Actions, leia o workflow, as ações reutilizadas e os logs do job. No GitLab CI, siga includes e pipelines filhos. No Azure Pipelines, siga templates, stages, jobs e tasks.
2. Localize a primeira falha causal na cadeia de dependências. Separe jobs com falha de jobs ignorados ou cancelados. Registre a etapa, a mensagem relevante e o link da execução, sem copiar segredos.
3. Compare com a última execução bem-sucedida equivalente. Confira mudanças em código, lockfiles, imagens de runner, permissões, cache, serviços e entradas. Diferencie falhas de build, teste, configuração, infraestrutura e indisponibilidade externa com evidências.
4. Entregue a causa confirmada ou hipótese sustentada, os passos de reprodução e a correção proposta. Para pedidos de diagnóstico, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reproduza a etapa com o mesmo comando, versões e entradas relevantes em ambiente seguro. Se a falha depender do runner ou de credenciais, use logs e uma execução autorizada equivalente. Registre as diferenças que limitam a reprodução.
2. Corrija a camada responsável e preserve as verificações obrigatórias. Para problemas de configuração, use o validador do provedor quando disponível. Para problemas intermitentes, compare execuções equivalentes e explique quando uma retentativa serve para diagnóstico.
3. Execute as verificações locais aplicáveis e confirme o resultado em uma execução do CI associada ao commit corrigido, quando houver acesso. Confira a etapa afetada e os jobs dependentes. Evite disparar etapas de publicação ou deploy fora do escopo autorizado.
4. Entregue o diagnóstico, as mudanças e os links das evidências. Informe separadamente o resultado local, o resultado do CI e qualquer validação que permaneça pendente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um job falha só no CI, reproduza com a mesma versão e variáveis, compare o log com uma execução verde, corrija a causa (por exemplo, uma dependência não fixada) e confirme com uma nova execução completa.

## Referência e skill relacionada

- [OpenAI Skills — gh-fix-ci](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci) para investigação de checks e logs. Esta skill acrescenta GitLab CI, Azure Pipelines e validação por commit.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) para falhas intermitentes de testes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
