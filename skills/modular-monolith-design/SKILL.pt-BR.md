---
name: modular-monolith-design
description: "Use when designing a modular monolith or untangling in-process module dependencies, shared data access, and transaction boundaries (e.g. split into modules with clear boundaries, modules reading each other's tables). Use ao criar ou reorganizar um monólito modular (p. ex.: dividir em módulos com fronteiras claras, módulos que leem as tabelas uns dos outros)."
---

# Arquitetura de monólitos modulares

## Parte 1 — Leitura e diagnóstico

1. Confirme a unidade de implantação, os processos de execução e os limites dos módulos. Mapeie um fluxo real da entrada até o banco, incluindo importações, chamadas em execução, eventos e tarefas assíncronas. Identifique dependências cíclicas, componentes compartilhados, acessos diretos a tabelas e transações que atravessam módulos.
2. Defina o responsável por cada regra e pelos dados que a sustentam. Diferencie interfaces para operações do domínio de leituras para relatórios e consultas. Registre as invariantes que exigem atomicidade e os casos em que dados defasados seriam aceitáveis. Use `domain-driven-architecture` quando os limites de negócio ainda estiverem em discussão.
3. Proponha um grafo de dependências e uma interface pública por módulo afetado. Escolha um fluxo representativo, defina os contratos a preservar e liste os acessos legados que ainda precisam ser migrados. Em modo somente leitura, entregue o diagnóstico e a sequência proposta sem alterar código, dados ou configuração.

## Parte 2 — Implementação e validação

1. Exponha operações do módulo por contratos internos e encapsule implementações e escritas. Para quebrar ciclos, coloque a coordenação do fluxo num ponto que possa chamar os módulos sem criar dependências recíprocas. Mantenha dependências em processo compatíveis com a implantação conjunta e preserve a semântica observável.
2. Migre um fluxo pelo ponto de entrada existente. Se a regra exigir escritas atômicas em módulos distintos, coordene a transação no caso de uso e faça as operações participarem da mesma transação local. Quando adotar eventos ou projeções, explicite o que acontece após o commit e como lidar com falhas e repetições. Um banco compartilhado pode atender vários módulos, com escritas sob responsabilidade do respectivo proprietário.
3. Para consultas e relatórios entre módulos, preserve as garantias de atualização e os contratos de leitura. Use uma consulta de leitura explícita ou uma projeção quando fizer sentido e registre as dependências do esquema. Se restarem acessos diretos legados, documente responsáveis e critérios para removê-los.
4. Teste as regras e os contratos dos módulos e repita o fluxo pelo ponto de entrada real com integração ao banco. Simule falha parcial e verifique o rollback das escritas que precisam ser atômicas. Teste concorrência e reprocessamento quando aplicáveis. Compare os resultados dos relatórios antes e depois. Use `architecture-tests-and-module-boundaries` para detectar ciclos e dependências proibidas e adote os controles em etapas para evitar novas violações.
5. Registre o primeiro fluxo migrado, as dependências ainda existentes e as verificações de compatibilidade. Use `incremental-legacy-modernization` para planejar mudanças posteriores.

Entregue o mapa de módulos e dados, os contratos do fluxo, a estratégia de transação e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se módulos acessam as tabelas uns dos outros, defina uma interface pública por módulo, mova o acesso a dados para dentro de cada um e verifique as fronteiras com um teste de arquitetura.

## Skills relacionadas

- [domain-driven-architecture](../domain-driven-architecture/SKILL.md) para modelar o domínio por contextos.
- [hexagonal-architecture](../hexagonal-architecture/SKILL.md) para isolar o domínio com portas e adaptadores.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
