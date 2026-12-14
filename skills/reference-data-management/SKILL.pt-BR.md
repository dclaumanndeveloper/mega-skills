---
name: reference-data-management
description: "Use when shared reference codes or lookup tables need ownership, versioned mappings, historical interpretation, or coordinated rollout. Use para governar códigos e tabelas de referência compartilhados, versionar mapeamentos e preservar a interpretação histórica."
---

# Gestão de tabelas de referência compartilhadas

## Parte 1 — Leitura e diagnóstico

1. Inventarie listas de códigos e classificações compartilhadas entre bancos, APIs, arquivos e relatórios. Identifique a fonte oficial, o responsável por cada lista, os consumidores, as versões publicadas e os locais onde os valores estão fixos no código.
2. Registre o identificador estável, o código por sistema, a descrição, o significado, o estado e a vigência. Procure códigos reutilizados, sinônimos, lacunas e significados conflitantes. Defina se cada consumidor resolve o valor pela versão publicada, pela data de negócio ou por ambas.
3. Classifique renomeações, inclusões, desativações, fusões e divisões. Mapeie o impacto sobre novas gravações, leitura histórica e relatórios. Defina como tratar códigos desconhecidos, fora de vigência ou ambíguos e quando encaminhá-los para revisão.

Em **modo somente leitura**, entregue inventário, matriz de consumidores e plano de publicação. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Publique versões imutáveis da lista e dos mapeamentos, com vigência, fonte, responsável e justificativa da mudança. Preserve versões necessárias ao replay e mantenha códigos desativados disponíveis para leitura histórica. Atribua um identificador novo quando mudar o significado e preserve a interpretação dos códigos já usados.
2. Versione correspondências por origem, destino, contexto e vigência. Em uma divisão de categoria, exija informação suficiente para escolher o destino. Se o contexto não resolver, preserve o código de origem e sinalize a pendência. Quando houver regra de rateio exclusivamente para relatórios, identifique-a como tal e confira a preservação dos totais.
3. Publique as versões lado a lado e ensaie a convivência de produtores e consumidores antigos e novos. Identifique a versão nas integrações ou fixe-a no contrato e no manifesto do lote. Defina como leitores tratam valores novos e como caches fixam ou invalidam a versão. Ative novas escritas após confirmar a compatibilidade dos leitores afetados.
4. Valide unicidade e integridade dos vínculos, intervalos conflitantes, códigos desativados, atrasos na chegada de dados e mapeamentos ambíguos. Compare relatórios usando a versão original e ensaie a reversão do roteamento sem reinterpretar valores já gravados. Acompanhe rejeições e uso por versão antes de aposentar compatibilidade antiga.

## Entrega e limites

Entregue a fonte versionada, os mapeamentos, o histórico de alterações, a matriz de compatibilidade, as evidências de teste e o procedimento de publicação e reversão.

Consulte `../data-contract-design-and-validation/SKILL.md` para garantias entre sistemas e `../temporal-data-modeling/SKILL.md` para vigência e correções retroativas. Em instalação parcial, use os contratos e mecanismos históricos disponíveis no projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao mudar a tabela de códigos de status, versione o mapeamento, preserve a interpretação dos registros históricos e coordene a publicação entre os sistemas que usam os códigos.
