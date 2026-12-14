---
name: database-performance-optimization
description: Use when diagnosing or improving database performance across relational and NoSQL engines, analyzing query plans, or measuring the impact of database changes. Use também para diagnosticar lentidão em bancos relacionais e NoSQL, analisar planos de consulta e otimizar desempenho.
---

# Otimização de desempenho de bancos de dados

Identifique o motor, meça o gargalo e entregue recomendações ou implemente melhorias conforme o escopo autorizado. Use a documentação da versão e do serviço gerenciado para motores e recursos específicos.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar o ambiente e medir

- Detecte motor e versão a partir da configuração, driver e metadados autorizados. Use o esquema da URL quando estiver disponível e preserve credenciais. Identifique ambiente, topologia, limites e dependências. Confirme fontes conflitantes antes de usar comandos específicos.
- Defina a carga representativa. Registre operação, volume, concorrência, parâmetros, estado do cache e período. Meça latência, vazão, erros, CPU, memória, I/O, locks ou contenção e atraso de replicação quando disponíveis.
- Comece com métricas históricas, estatísticas agregadas e planos estimados ou históricos. Use planos com execução em teste ou em ambiente autorizado após avaliar custo, locks e efeitos sobre dados. Proteja valores de consultas, chaves e documentos em evidências.

## 2. Usar as ferramentas do motor

| Motor | Exemplos de evidência |
| --- | --- |
| PostgreSQL | EXPLAIN, estatísticas de tabelas e índices, pg_stat_statements quando disponível |
| MySQL e MariaDB | EXPLAIN, Performance Schema e consultas lentas quando disponíveis. Confira diferenças entre versões e motores. |
| SQL Server | Planos estimados, Query Store, esperas e estatísticas de I/O |
| SQLite | EXPLAIN QUERY PLAN, estatísticas e padrões de bloqueio ou checkpoint |
| Oracle e outros relacionais | Planos, métricas e interfaces suportadas pela versão e licença |
| MongoDB e outros bancos de documentos | Planos do motor, documentos examinados, índices e distribuição das consultas |
| Redis e outros bancos chave-valor | Latência por comando, memória, expiração, remoções por pressão e chaves com tráfego concentrado |
| Cassandra, DynamoDB e outros bancos distribuídos | Distribuição de partições, tráfego concentrado, throttling, consistência e custo |
| Elasticsearch e OpenSearch | Métricas de shards, consultas lentas, pressão da JVM e recursos de perfil em ambiente apropriado |

Para motores fora da tabela, confirme o modelo de dados e consulte documentação oficial sobre planos, métricas, indexação e alteração de configuração. Entregue o diagnóstico disponível e indique a evidência específica que falta.

## 3. Recomendar ou implementar

- Correlacione o consumo com as operações afetadas. Avalie filtros, ordenação, seletividade, estimativas, varreduras, índices e leituras ou gravações amplificadas. Em bancos distribuídos, considere chaves de partição, distribuição de tráfego e consistência.
- Priorize mudanças sustentadas pelas medições. Compare ajustes de consulta, índice, modelo, configuração ou concorrência. Verifique equivalência dos resultados e impacto sobre escritas, armazenamento, réplicas e outras operações.
- Quando a implementação estiver autorizada, prepare as alterações versionadas e teste com dados representativos. Avalie locks, espaço necessário, compatibilidade e reversão antes de aplicar DDL ou alterar capacidade ou configuração em ambiente compartilhado. Use variantes online ou concorrentes quando o motor, a versão e a carga permitirem.
- Preserve dados, acessos e configurações atuais. Para alterações de esquema, reutilize [orm-schema-remediation](../orm-schema-remediation/SKILL.md) quando aplicável. Para mudanças que dependam de recuperação de dados, consulte [backup-and-recovery](../backup-and-recovery/SKILL.md).

## 4. Verificar e entregar

Repita a carga em condições comparáveis. Registre o ambiente, causa ou hipótese, alterações propostas ou aplicadas, métricas antes e depois, efeitos colaterais e reversão, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Identifique medições e validações pendentes por ambiente. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma consulta fizer muitas leituras para retornar poucos registros, valide filtros, ordenação e cardinalidade antes de propor um índice. Teste a mesma consulta com dados representativos e compare latência e I/O. Confira também o custo nas gravações e a forma de reverter a mudança.

## Skills relacionadas

- [database-maintenance-and-version-upgrades](../database-maintenance-and-version-upgrades/SKILL.md) para estatísticas, inchaço e manutenção que afetam o desempenho.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [database-observability-and-alerting](../database-observability-and-alerting/SKILL.md).
