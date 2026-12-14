---
name: data-incident-response
description: "Use when published datasets contain incorrect, incomplete, duplicated, or stale data and downstream consumers may already be affected (e.g. bad or corrupted data reached production or customers, trace wrong records to the source, repair and reprocess). Use na resposta a incidentes de dados publicados (p. ex.: dados errados ou corrompidos em produção ou nos clientes, rastrear registros incorretos até a origem, reparar e reprocessar)."
---

# Resposta a incidentes de dados

## Parte 1 — Leitura e diagnóstico

1. Acione o responsável conforme `incident-response`. Registre início provável, detecção, versões e períodos suspeitos. Identifique a última publicação confiável. Separe a hipótese inicial, os erros confirmados e os recortes ainda sem evidência.
2. Compare versões e resultados com a fonte no mesmo ponto lógico. Use manifestos, checkpoints, histórico das transformações e `data-lineage-catalog` para rastrear o erro até painéis, APIs, tabelas derivadas e exportações. Distinga o que foi publicado, o que foi efetivamente consumido e o que ainda não pôde ser verificado.
3. Preserve evidências, versões e identificadores com acesso restrito. Estime impacto por consumidor, período e decisão dependente. Defina quais saídas precisam ser suspensas, sinalizadas ou corrigidas primeiro e quem pode autorizar a intervenção. Em modo somente leitura, entregue diagnóstico e mitigação proposta.

## Parte 2 — Implementação e validação

1. Contenha a propagação com o controle autorizado de menor alcance que proteja os consumidores. Bloqueie publicações ou distribuições afetadas e sinalize saídas incorretas. Quando houver uma versão anterior confiável e adequada, disponibilize-a com indicação do recorte e da atualização. Preserve os dados necessários à investigação.
2. Corrija a causa e recalcule os recortes afetados em saída isolada com `historical-data-backfill` quando aplicável. Compare chaves, contagens e medidas com a fonte correta usando `cross-system-data-reconciliation`. Verifique que a correção não elimina atualizações válidas e que períodos não afetados permanecem consistentes.
3. Publique a revisão autorizada e confirme a versão efetiva em tabelas derivadas, painéis, caches e exportações controladas. Registre a relação entre versões corrigidas e substituídas. Para relatórios já emitidos, identifique o que precisa ser republicado e encaminhe a comunicação ao responsável autorizado. Mantenha pendente o que ainda não puder ser confirmado no consumidor.
4. Retome a publicação após verificar a correção, a entrega aos consumidores críticos e a normalização dos indicadores acordados. Adicione verificações de regressão pela `data-quality-validation`. Registre evidências, impacto residual e ações com responsáveis.

Entregue a linha do tempo, o mapa de impacto, as versões corrigidas, as evidências no destino e o estado de relatórios e consumidores ainda pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma tabela publicada passou a ter linhas duplicadas, avise os consumidores, interrompa a publicação, corrija a carga, republique a partir de um ponto confiável e compare contagens e somas com a fonte antes de normalizar.
