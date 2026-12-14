---
name: change-data-capture
description: Use when designing, implementing, or testing continuous database change capture and recovery with snapshots and checkpoints. Use também para avaliar, desenhar, implementar ou testar captura contínua de alterações de dados (CDC), snapshots e checkpoints.
---

# Captura de alterações de dados (CDC)

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## Avaliar e desenhar

- Confirme motor, versão, topologia, volume, taxa de escrita, fonte de verdade, destino e atraso tolerado. Verifique suporte da plataforma e do conector a captura por log, snapshot, failover e evolução de esquema.
- Defina chaves, operações, transformações, limites de ordenação e tratamento de exclusões e mudanças de chave. Use acesso mínimo e filtre campos sensíveis. Dimensione retenção dos logs considerando o tempo de recuperação e o impacto na origem.

## Implementar captura e retomada

- Vincule o snapshot a um ponto de captura consistente. Processe as alterações concorrentes sem lacunas e proteja o destino de sobrescritas por registros antigos do snapshot. Persista checkpoints depois de confirmar os efeitos no destino e avance até a última posição contígua por partição, quando aplicável.
- Use upserts, exclusões e deduplicação que sejam seguras sob reentrega. Preserve versões ou posições quando necessárias para impedir que eventos antigos revertam estados recentes. Documente as garantias reais entre origem, conector e destino.
- Versione configuração e transformações. Se um esquema incompatível impedir processamento, preserve a posição, pause o fluxo afetado e confirme a correção antes de retomar. Se o histórico necessário expirar, planeje uma nova cópia consistente e reconcilie o destino.
- Monitore atraso, falhas, última posição aplicada, retenção de logs e pressão na origem. Use [modelos de leitura](../read-models-and-projections/SKILL.md) para consumidores derivados e [migração de dados](../database-migration/SKILL.md) quando houver troca do banco.

## Testar e entregar

- Em um ambiente autorizado, teste inserções, atualizações e exclusões durante e após a cópia, reinício, falha entre gravação e checkpoint, duplicatas, alteração de esquema e recuperação de histórico expirado. Inclua failover quando pertinente.
- Compare origem e destino no mesmo ponto lógico usando contagens, chaves e invariantes. Registre tempo de recuperação, atraso e impacto na origem. Entregue desenho, configuração, testes, evidências e passos de retomada, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Identifique etapas que dependem de acesso ou autorização para ativação. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para alimentar um índice a partir do PostgreSQL, obtenha um snapshot ligado à posição de captura. Aplique mudanças posteriores usando a chave e a versão do documento. Teste exclusões e reinícios e compare o estado do índice e do banco no mesmo ponto lógico.

## Skills relacionadas

- [lakehouse-table-maintenance](../lakehouse-table-maintenance/SKILL.md) para manter tabelas de lakehouse alimentadas por mudanças.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
