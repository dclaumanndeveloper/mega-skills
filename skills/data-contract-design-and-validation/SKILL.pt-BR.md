---
name: data-contract-design-and-validation
description: "Use when a published dataset needs producer and consumer guarantees for schema, meaning, freshness, or compatible changes. Use ao definir, versionar ou validar contratos de dados."
---

# Contratos de dados entre produtores e consumidores

## Parte 1 — Leitura e diagnóstico

1. Identifique o conjunto de dados publicado, o responsável, os consumidores e seus usos críticos. Mapeie os canais de publicação, o esquema observado, a granularidade, as chaves e as garantias implícitas. Use a linhagem e confirme com os consumidores quais propriedades sustentam suas consultas ou pipelines.
2. Especifique tipos, nulabilidade, valores permitidos, unidades, significado de campos, restrições e exemplos. Registre escopo de acesso, retenção e finalidade quando aplicáveis. Defina o intervalo esperado de publicação, como medir atraso, o fuso ou corte lógico e o comportamento para ausência, publicação parcial e correções.
3. Compare a versão candidata com a existente. Avalie alterações de esquema e mudanças semânticas, como trocar centavos por unidades inteiras mantendo o tipo. Registre consumidores afetados, o plano de convivência e as condições de retirada. Em modo somente leitura, entregue o contrato proposto e o parecer de impacto.

## Parte 2 — Implementação e validação

1. Versione o contrato perto do produtor e vincule a revisão à versão publicada. Use o formato existente na stack e mantenha verificáveis as propriedades que podem ser automatizadas. Para mudanças incompatíveis, preserve as garantias do canal anterior durante a transição e disponibilize um caminho explicitamente versionado para o consumidor migrado.
2. Valide em CI a compatibilidade do esquema e use exemplos representativos para testar significado, granularidade e unidades. Execute consultas ou transformações de consumidores representativos contra dados de teste. Verifique remoção de campo, tipo preservado com unidade alterada, chave duplicada e lote incompleto.
3. Aplique em execução as verificações que dependem dos dados publicados. Meça atualização pela referência acordada e registre atraso, dados parciais e última versão válida como estados distintos. Configure o comportamento conforme o contrato, como bloquear a publicação inválida ou sinalizar atraso aos consumidores. Use `data-quality-validation` para implementar os controles recorrentes.
4. Ensaie a transição com consumidores de versões distintas. Confirme que um consumidor antigo não recebe silenciosamente a unidade nova e que o consumidor atualizado lê a versão prevista. Após a mudança, verifique o contrato efetivo e o atraso no caminho real. Use `event-schema-evolution` quando a mudança envolver eventos publicados e `data-lineage-catalog` para registrar dependências.

Entregue o contrato versionado, o mapa de consumidores, os resultados de compatibilidade e a estratégia de publicação e retirada.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para a tabela de pedidos consumida por financeiro e marketing, publique o contrato com tipos, nulabilidade, unidade do valor em centavos e atualização diária até as 6h, valide cada publicação contra ele e trate a mudança de centavos para reais como incompatível, com período de convivência.

## Skills relacionadas

- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) para donos e níveis de serviço dos produtos de dados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
