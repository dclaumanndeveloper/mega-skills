---
name: unused-code-and-data-cleanup
description: Use when identifying unused code or data, removing confirmed dead code with regression tests, or preparing data archival or deletion for approval.
---

# Limpeza de código e dados sem uso

Inventarie candidatos, determine quem ainda pode depender deles e entregue um relatório. Remova código confirmado conforme o escopo e prepare o plano de arquivamento ou exclusão de dados para aprovação.

## 1. Investigar uso

- Defina a revisão, os ambientes, os módulos e as fontes de evidência. Inventarie símbolos, rotas, dependências, flags, jobs, tabelas, colunas e objetos de armazenamento pertinentes. Colete metadados e contagens sanitizadas.
- Cruze referências estáticas com configuração, registros de execução, contratos e dependências externas. Procure chamadas dinâmicas, reflexão, descoberta de plugins, CLI, scripts operacionais, tarefas agendadas e consumidores de versões antigas. Para dependências de pacote, confira imports, plugins de build, ferramentas de CI e dependências pares.
- Para dados, use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para rastrear consumidores e origens. Confira pipelines, dashboards, auditoria, cópias e reprocessamento. Avalie a cobertura e a janela da telemetria, incluindo ciclos sazonais, jobs raros e ambientes pouco observados.
- Classifique cada candidato como em uso, sem uso confirmado ou pendente de evidência. Ausência de referências ou tráfego isoladamente deixa a análise em aberto quando a cobertura for insuficiente.

## 2. Remover código confirmado

- Faça mudanças pequenas e reversíveis. Remova o código e as referências associadas, preservando comportamento e contratos públicos. Para rotas, eventos ou exports publicados, use [api-contract-compatibility](../api-contract-compatibility/SKILL.md) quando aplicável. Planeje descontinuação se ainda houver consumidores.
- Atualize manifestos e lockfiles pelo gerenciador do projeto quando retirar dependências. Para flags, confirme a configuração de todos os ambientes e preserve o comportamento esperado após retirar o caminho antigo.
- Execute build, análise estática e as suítes afetadas. Use [automated-regression-testing](../automated-regression-testing/SKILL.md) para verificar rotas, jobs e consumidores pertinentes. Registre quais checks passaram e quais ficaram pendentes.

## 3. Preparar arquivamento ou exclusão de dados

- Confirme responsáveis, finalidade do dado, retenção, restrições contratuais ou legais e dependências de recuperação. Compare arquivamento, desativação de acesso e exclusão conforme a finalidade e a política do projeto.
- Prepare um plano com ambiente, objeto, filtros ou partições exatas, contagem prevista, dependências e efeitos em cascata ou replicação. Defina proteção do arquivo, prazo de retenção, validação e recuperação. Quando aplicável, verifique cópia recuperável com [backup-and-recovery](../backup-and-recovery/SKILL.md).
- Valide em leitura ou ensaie em ambiente isolado. Antes de executar arquivamento que retire dados ativos ou qualquer exclusão, obtenha aprovação explícita do alvo, conjunto de dados e operação. Se autorizada, reconfirme o recorte, execute conforme o plano e verifique integridade e contagens após a mudança.

## 4. Entregar

Para cada candidato, informe revisão ou ambiente, evidência de uso, cobertura, estado e decisão. Liste arquivos alterados, testes executados, plano de reversão e dados aguardando aprovação. Identifique claramente quais operações de dados foram apenas preparadas e quais foram executadas.

### Exemplo

Se uma tabela não recebeu consultas no último mês, verifique jobs e dashboards trimestrais e a retenção antes de propor arquivamento. Se uma função privada não tiver referências estáticas ou dinâmicas e os testes dos módulos afetados passarem após removê-la, registre o diff e a evidência da regressão.
