---
name: plugin-extension-architecture
description: "Use when designing a host-managed plugin extension registry for third-party extensions, compatibility and contract versions, activation, upgrades, disabling and capability revocation. Use ao projetar pontos de extensão e o ciclo de vida de plugins, registro de extensões de terceiros no aplicativo hospedeiro, ativação e revogação de acesso."
---

# Arquitetura extensível por plugins

Para desenvolver e empacotar um plugin concreto contra a API de extensão já existente do framework hospedeiro, use [framework-plugin-development](../framework-plugin-development/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Identifique os comportamentos que precisam ser extensíveis, quem publica os plugins e quais invariantes pertencem à aplicação hospedeira. Escolha um ponto de extensão representativo e defina entradas, saídas, erros, ordenação e resolução de conflitos entre extensões.
2. Defina o contrato do manifesto e da interface de extensão. Registre identificador, versão do plugin, faixa de versões do contrato, capacidades requeridas e escopo de ativação. Planeje o comportamento de plugins ausentes, duplicados, incompatíveis ou com dependências indisponíveis.
3. Classifique a confiança do código, os dados e recursos a que ele pode ter acesso e o impacto de uma falha. Use execução em processo apenas quando a origem e o efeito forem aceitáveis para a aplicação. Para código de terceiros sem confiança suficiente, use uma fronteira de execução isolada que imponha permissões e limites fora do processo hospedeiro.
4. Planeje registro, ativação, atualização, desativação e remoção, incluindo o tratamento de estado persistente, tarefas agendadas e alterações já aplicadas. Em modo somente leitura, entregue os achados e o plano de extensão.

## Parte 2 — Implementação e validação

1. Implemente um registro de extensões e um plugin de referência. Verifique identidade do pacote, compatibilidade e capacidades antes de ativar. Exponha somente a interface pública e as operações autorizadas. Aplique limites de concorrência, tempo e recursos no ambiente de execução e registre falhas por extensão.
2. Separe registro de ativação. Ensaie a atualização antes de encaminhar chamadas para a nova versão. Se o estado mudar de formato, documente a compatibilidade ou a migração de retorno e confirme a recuperação antes do corte. Quando a reversão de estado for inviável, mantenha a extensão suspensa até uma recuperação compatível.
3. Na desativação, pare novas chamadas e agendamentos. Faça workers validarem a versão vinculada à tarefa e o estado de ativação no ponto de execução, inclusive em tarefas já reservadas. Drene ou concilie trabalho em andamento e verifique efeitos já iniciados antes de remover dados ou revogar dependências. Em caso de falha, preserve o comportamento do núcleo ou devolva o erro previsto pelo contrato.
4. Teste registro, ativação, atualização e desativação. Inclua versão incompatível, capacidade negada, falha durante inicialização, timeout durante execução, tarefa antiga após desativação e reversão com estado migrado. Use `architecture-tests-and-module-boundaries` para verificar dependências internas e `release-versioning-and-publishing` para a publicação dos artefatos.

Entregue o contrato de extensão, o manifesto, a matriz de compatibilidade, o plugin de referência ou o plano de implementação e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para permitir plugins, defina os pontos de extensão e o manifesto com versão do contrato, o ciclo de instalar, ativar, atualizar e desativar, e teste um plugin incompatível sendo recusado.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre pendências.
