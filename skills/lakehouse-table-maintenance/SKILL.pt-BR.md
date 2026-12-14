---
name: lakehouse-table-maintenance
description: "Use when maintaining lakehouse tables with small files, compaction, or snapshot and file retention. Use ao planejar compactação e expiração segura em tabelas Iceberg ou Delta Lake."
---

# Manutenção de tabelas lakehouse

## Parte 1 — Leitura e diagnóstico

1. Identifique formato, catálogo, versões dos motores e operações suportadas. Mapeie escritores, leitores longos, streams, checkpoints e consultas históricas. Meça tamanho e número de arquivos, latência, custo de leitura e crescimento de metadados.
2. Selecione partições e critérios de compactação com base na carga observada. Defina a janela mínima de retenção a partir das transações em andamento, do atraso e da recuperação dos leitores, das consultas históricas e das políticas aplicáveis. Registre snapshots ou referências que precisam ser preservados e quem os usa.
3. Separe reescrita de arquivos, expiração de versões e remoção física. Identifique quais garantias vêm do formato e quais dependem do motor. Em modo somente leitura, entregue o inventário, os candidatos e o plano de validação.

## Parte 2 — Implementação e validação

1. Use as operações nativas e compatíveis com os leitores. Compacte um subconjunto em teste e compare o mesmo recorte lógico antes e depois. Confira contagens, chaves, métricas e exclusões. Com escritas concorrentes, verifique se a publicação usa o controle transacional do formato. Em conflito, reavalie a versão atual antes de repetir a reescrita.
2. Teste ingestão durante a compactação, consultas longas e retomada de streams a partir de checkpoints relevantes. Confirme que escritas novas e exclusões são preservadas e que leitores não interpretam a reescrita física como novos fatos. Meça arquivos, latência, custo e impacto no atraso de ingestão.
3. Antes de expirar versões ou remover arquivos, confira a retenção vigente, referências protegidas e a retomada dos consumidores. Liste candidatos quando houver modo de simulação e confirme o recorte autorizado. Em Iceberg, considere as referências e as operações nativas de expiração e limpeza. Em Delta Lake, confira retenção do log e dos arquivos conforme a versão e os consumidores. Preserve recursos quando não conseguir verificar se ainda são referenciados. Use `data-retention-lifecycle` para as regras de guarda e `backup-and-recovery` quando houver requisito de restauração independente.
4. Registre versões, partições e resultados. Verifique novamente as consultas e os checkpoints protegidos após as etapas autorizadas. Documente o que pode ser revertido enquanto os arquivos existem e como recuperar dados quando a remoção física inviabilizar essa reversão.

Entregue o diagnóstico, a política de compactação e expiração, os resultados dos ensaios e as operações pendentes ou realizadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma tabela acumulou milhares de arquivos pequenos, agende a compactação fora do horário de pico e a expiração de snapshots respeitando a retenção, e confirme que leituras e o histórico necessário continuam íntegros.
