---
name: database-maintenance-and-version-upgrades
description: "Use when planning routine database maintenance (statistics, vacuum, index and table bloat, storage) or an in-place major version upgrade or patch of a database engine, with rehearsal, rollback, and verification. Use para planejar a manutenção rotineira de bancos de dados (estatísticas, vacuum, inchaço de índices e tabelas, armazenamento) ou o upgrade de versão ou patch do motor, com ensaio, reversão e verificação."
---

# Manutenção de bancos de dados e upgrade de versão

Esta skill trata de **manter e atualizar o mesmo banco ao longo do tempo**. Consultas lentas ficam em [database-performance-optimization](../database-performance-optimization/SKILL.md), a mudança de esquema em [zero-downtime-schema-migrations](../zero-downtime-schema-migrations/SKILL.md), a mudança de motor ou de instância em [database-migration](../database-migration/SKILL.md), cópias e restauração em [backup-and-recovery](../backup-and-recovery/SKILL.md) e réplicas em [database-replication-and-failover](../database-replication-and-failover/SKILL.md). Aja somente em bancos autorizados e prefira primeiro um ambiente de teste.

## Parte 1 — Leitura e diagnóstico

1. Identifique o motor, a versão, a edição, a data de fim de suporte, a topologia (primário, réplicas), o tamanho dos dados, as janelas de baixo uso e as dependências (aplicações, extensões, drivers, ferramentas de backup).
2. Meça o estado de manutenção: idade das estatísticas do otimizador, linhas mortas e inchaço de tabelas e índices, uso e crescimento de disco, transações longas que impedem a limpeza, fragmentação, índices sem uso ou duplicados e filas de replicação.
3. Verifique o que está automatizado e o que está falhando: rotinas de limpeza automática, reindexação, rotação de logs, verificação de integridade e alertas de espaço. Cada rotina precisa de dono, frequência e alerta de falha.
4. Para upgrade, leia as notas de versão e liste mudanças incompatíveis, recursos removidos, mudanças de comportamento do otimizador, de colação e de parâmetros padrão, e a compatibilidade de extensões, drivers e ORMs. Defina se o caminho é no local, com réplica (troca de papéis) ou por cópia lógica.
5. Defina o plano de reversão e o ponto sem volta de cada caminho, o tempo de indisponibilidade aceitável e quem decide.

Em **modo somente leitura**, entregue o estado, os riscos do upgrade e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o banco.

## Parte 2 — Implementação e validação

1. Automatize a manutenção rotineira conforme o motor: limpeza e análise de estatísticas, reindexação sem bloqueio quando possível, remoção de dados expirados em lotes e monitoramento de espaço com alerta antes do limite. Evite operações que bloqueiem tabelas em horário de uso.
2. Teste o upgrade em uma cópia recente da produção: restaure o backup, execute o procedimento, rode as verificações de integridade e os testes da aplicação, compare os planos das consultas mais importantes e a performance antes e depois.
3. Atualize antes os drivers e as ferramentas dependentes, e ajuste os parâmetros que mudaram de padrão em vez de aceitá-los sem revisão.
4. Execute em produção com backup verificado imediatamente antes, janela comunicada, critério de interrupção e acompanhamento das métricas. Após a conclusão, atualize as estatísticas, reconstrua o que a versão exigir e mantenha o ambiente antigo disponível pelo prazo da reversão.
5. Registre o procedimento, os tempos medidos e as lições, e revise a política de manutenção.

## Entrega

Entregue o diagnóstico de manutenção, as rotinas automatizadas com alertas, o plano de upgrade com resultado do ensaio, os critérios de reversão, as métricas antes e depois e as pendências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um PostgreSQL próximo do fim de suporte, ensaie o upgrade de versão em uma cópia restaurada do backup, atualize drivers e extensões, compare os planos das dez consultas mais pesadas, execute em janela com réplica pronta para reversão e atualize as estatísticas ao final.

## Skills relacionadas

- [database-migration](../database-migration/SKILL.md) para mover dados entre instâncias ou motores diferentes.
- [database-performance-optimization](../database-performance-optimization/SKILL.md) para consultas e índices lentos.
- [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) para o sistema operacional do servidor.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
