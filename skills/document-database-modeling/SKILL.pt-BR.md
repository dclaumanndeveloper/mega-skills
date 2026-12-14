---
name: document-database-modeling
description: "Use when designing document database schemas, choosing embedded data versus references, or reviewing document growth and atomic update boundaries. Use ao modelar coleções e documentos com base nos acessos e na consistência."
---

# Modelagem de bancos de documentos

## Parte 1 — Leitura e diagnóstico

1. Mapeie consultas, filtros, ordenação, paginação e operações de escrita. Registre frequência, cardinalidade e crescimento esperado. Identifique os dados lidos em conjunto, os que mudam de forma independente e quais invariantes uma operação precisa preservar.
2. Compare incorporar dados ao documento, guardar referências e copiar um subconjunto de campos. Incorpore dados de tamanho limitado quando fizer sentido lê-los e atualizá-los junto com o documento. Use referências quando o ciclo de vida for independente ou a coleção de itens puder crescer sem limite. Defina uma fonte oficial e a tolerância a atraso para cada cópia derivada. Diferencie cópia histórica deliberada, como o preço pago, de uma descrição corrente que pode mudar.
3. Identifique limites de tamanho, contenção e garantias de atomicidade do motor. Para invariantes entre documentos, verifique se o modelo pode manter a decisão em uma fronteira atômica suportada ou se precisa de transação ou reconciliação. Registre versões antigas, campos ausentes e garantias de leitura durante a transição. Em revisão somente leitura, entregue o desenho e os riscos com evidências.

## Parte 2 — Implementação e validação

1. Modele uma coleção piloto com identificadores estáveis, validação de esquema e índices alinhados aos acessos reais. Separe listas de crescimento ilimitado em uma coleção paginável ou limite explicitamente a parcela incorporada. Defina o que o leitor faz quando uma referência estiver ausente, removida ou inacessível.
2. Aplique atualizações atômicas ou condicionais conforme as garantias exigidas. Defina como lidar com repetição e concorrência, inclusive atualizações de campos diferentes. Quando a aplicação mantiver cópias atualizadas, teste a propagação e a recuperação após falhas parciais. Preserve os campos históricos conforme a regra de negócio.
3. Valide leitores e escritores nas versões de documento que coexistem. Diferencie campo ausente, nulo e preenchido por padrão. Use validação gradual e um mecanismo compatível de migração quando preciso. Para mudanças em tráfego ativo, consulte `zero-downtime-schema-migrations` e confirme as garantias específicas do banco de documentos.
4. Teste pelo ponto de entrada real a consulta principal, documentos no limite de crescimento, atualizações concorrentes, dados antigos e referências inválidas. Use um pedido com preço congelado, descrição atualizada e histórico de eventos crescente para conferir as decisões de modelagem. Compare documentos examinados, latência e custo de escrita em volume representativo. Use `database-performance-optimization` para aprofundar a análise dos planos.

Entregue o desenho das coleções, as decisões de incorporação e referência, as fronteiras de consistência, a estratégia para versões antigas e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para pedidos com itens, decida entre embutir os itens (leitura em um acesso) e referenciá-los (itens ilimitados), confirme o limite de tamanho do documento e as atualizações atômicas necessárias.

## Skills relacionadas

- [graph-data-modeling-and-queries](../graph-data-modeling-and-queries/SKILL.md) para modelar relações como grafo.
- [geospatial-data-modeling-and-queries](../geospatial-data-modeling-and-queries/SKILL.md) para modelar dados geoespaciais.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
