---
name: zero-downtime-schema-migrations
description: Use when reviewing, implementing, or rehearsing schema changes for databases serving live traffic and mixed application versions. Use também para revisar, planejar ou executar migrações de esquema sem downtime com tráfego ativo.
---

# Migrações de esquema sem indisponibilidade

Planeje mudanças compatíveis com tráfego ativo e versões simultâneas. Confirme por ensaio se a estratégia atende à janela e aos limites do serviço.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Revisar o plano

- Identifique motor, versão, topologia, tabelas, índices, volume, taxa de escrita, transações longas e consumidores. Inclua workers, jobs, scripts e réplicas. Consulte a documentação da versão para verificar locks, reescrita de tabelas, opções de DDL online e efeitos sobre replicação.
- Documente a sequência de expansão, transição e remoção. Para cada etapa, verifique compatibilidade da versão antiga e nova com o esquema corrente, incluindo rollback. Preserve migrations já aplicadas e use [orm-schema-validation](../orm-schema-validation/SKILL.md) para confirmar o esquema esperado.
- Defina limites de lock, latência, atraso de replicação e uso de disco. Registre condições de avanço, pausa e recuperação. Identifique operações irreversíveis e confirme autorização antes de aplicá-las. Se a plataforma não sustentar os limites, registre a necessidade de outra estratégia ou janela.

## 2. Implementar em etapas

1. **Expansão.** Adicione a estrutura com comportamento compatível. Use recursos online ou concorrentes quando suportados e verifique também as fases em que a operação exige locks.
2. **Transição.** Implante código compatível com as duas estruturas quando aplicável. Migre leituras ou escritas em etapas. Quando houver duas representações, defina fonte de verdade, consistência e estratégia para conflitos.
3. **Preenchimento.** Complete os dados em lotes retomáveis e idempotentes. Use checkpoints e condições que protejam gravações concorrentes. Controle taxa e tamanho do lote conforme latência, locks e atraso das réplicas. Revalide invariantes após a carga.
4. **Remoção.** Aguarde a retirada dos consumidores antigos e a conclusão da janela de reversão exigida. Após confirmar ausência de dependências, aplique restrições ou remova estruturas obsoletas com a autorização pertinente.

## 3. Ensaiar, verificar e entregar

- Em ambiente autorizado com dados e carga representativos, teste versão antiga e nova, escrita concorrente, timeout de lock, atraso de réplica, falha parcial, retomada e reversão por etapa. Diferencie o que foi medido em ensaio do que foi verificado no destino real.
- Registre a duração do DDL e do preenchimento, a pressão em banco e réplicas e o comportamento do fluxo principal. Em caso de resultado indeterminado, consulte catálogo, histórico de migrations e checkpoints antes de repetir.
- Entregue código, migrations, passos de deploy, resultados e pendências, reportando riscos e achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Vincule os critérios à [revisão de release](../release-readiness-review/SKILL.md). Se houver execução autorizada em produção, confira a revisão e a saúde do serviço após cada etapa. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para adicionar uma coluna obrigatória, crie-a inicialmente anulável. Implante a escrita do novo campo e preencha os registros antigos em lotes sem sobrescrever valores gravados pela aplicação. Confira que todos os escritores ativos preenchem o campo e que não restam nulos antes de validar a restrição pelo mecanismo do banco.

## Skills relacionadas

- [migration-risk-classification](../migration-risk-classification/SKILL.md) para classificar o risco de cada migração.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
