---
name: saas-tenant-placement-architecture
description: "Use when a SaaS platform needs to place tenants in shared pools, deployment cells, or dedicated instances, or move them between placements. Use ao definir a alocação e o roteamento de clientes SaaS."
---

# Arquitetura de distribuição de clientes SaaS

## Parte 1 — Leitura e diagnóstico

1. Inventarie unidades de implantação, regiões e dependências de cada cliente, incluindo processamento, bancos, filas, caches, busca, arquivos, telemetria e backups. Identifique o registro oficial que associa cada organização ao ambiente em que opera e todos os caminhos que consultam ou armazenam essa associação.
2. Defina restrições de residência e compromissos contratuais antes de avaliar capacidade, custo e nível de serviço. Compare infraestrutura compartilhada, células de implantação com grupos de clientes e instâncias dedicadas. Registre critérios mensuráveis para alocação inicial, capacidade reservada e realocação. Considere carga de pico, contenção por cliente, impacto da falha de uma célula e margem no destino.
3. Defina o contrato do registro de alocação, com identidade da organização, destino, região, revisão e estado da transferência. Mapeie as dependências que precisam se mover conjuntamente e as que podem permanecer compartilhadas. Planeje a condição que bloqueia novas operações no destino antigo e quem pode autorizar a transferência. Em modo somente leitura, entregue o diagnóstico e o plano.

## Parte 2 — Implementação e validação

1. Resolva o destino usando a organização autenticada e o registro oficial. Aplique a alocação em APIs e tarefas assíncronas. Valide se a organização pode operar no destino no ponto de leitura ou escrita. Quando a alocação estiver desconhecida ou a revisão estiver desatualizada, revalide antes de servir dados ou produzir efeitos. Preserve o isolamento conforme `authorization-and-tenant-isolation`.
2. Antes de transferir, verifique se todos os componentes do destino atendem às restrições do cliente, inclusive cópias temporárias, logs, backups e rotas de recuperação. Reserve capacidade e ensaie com dados sintéticos. Reutilize `database-migration` para transportar e reconciliar os dados e `incremental-legacy-modernization` para a transferência de autoridade de escrita quando houver coexistência.
3. No corte autorizado, trate filas e operações em andamento conforme sua revisão de alocação. Bloqueie operações antigas no ambiente de origem e publique a revisão nova após as verificações de integridade. Invalide caches de roteamento e confirme que workers com estado antigo não podem agir em nome daquela organização no destino incorreto.
4. Teste mudança de pool compartilhado para ambiente dedicado, cache atrasado, worker reiniciado e destino incompatível com residência. Confira chamadas, eventos, filas e cópias de dados por organização. Se houver reversão, comprove que a rota escolhida continua autorizada e que os dados aceitos após o corte foram reconciliados antes de voltar. Ao encerrar a janela de reversão, aplique a política de retenção às cópias antigas e verifique a retirada das rotas legadas.

Entregue a matriz de alocação, o contrato de roteamento, os critérios de capacidade e residência, o plano de transferência e as evidências dos testes. Para dimensionar réplicas dentro do ambiente escolhido, use `autoscaling-and-capacity-management`.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um cliente grande com exigência de isolamento, defina em que modelo ele fica (pool compartilhado, célula ou instância dedicada), configure o roteamento e teste a migração de um tenant entre alocações.
