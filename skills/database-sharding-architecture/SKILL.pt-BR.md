---
name: database-sharding-architecture
description: "Use when selecting a database shard key, designing cross-shard routing, or rebalancing data across database instances. Use ao projetar sharding de bancos, escolher a chave de distribuição ou rebalancear shards."
---

# Arquitetura de sharding de bancos de dados

## Parte 1 — Leitura e diagnóstico

1. Meça tamanho, crescimento e vazão, além de latência e saturação nos picos. Identifique os acessos que dominam a carga, suas chaves e a distribuição por volume e frequência. Confirme qual limite exige sharding e avalie o impacto das opções que mantêm um banco único.
2. Compare chaves candidatas quanto a cardinalidade, estabilidade, concentração de carga, localidade das consultas e fronteiras transacionais. Compare distribuição por faixa, hash ou diretório segundo o padrão de acesso. Verifique se a unidade mais quente pode ser subdividida sem violar invariantes. Distinga concentração em uma faixa de concentração em uma única chave. Registre como tratar unicidade, consultas sem a chave, ordenação e transações entre shards.
3. Defina o mapa oficial que associa partições lógicas a instâncias físicas, sua versão e a autoridade de escrita por partição. Defina critérios para dividir ou mover partições e limites de atraso, divergência e impacto no tráfego. Inclua capacidade temporária, cópias auxiliares e restrições de residência. Em revisão somente leitura, entregue diagnóstico e plano.

## Parte 2 — Implementação e validação

1. Use o roteamento nativo do banco quando ele atender aos requisitos. Caso exista um roteador da aplicação, mantenha a resolução centralizada. Confira a associação da chave no destino antes de aceitar operações. Defina como recarregar um mapa desatualizado. Limite a concorrência e o tempo de consultas entre shards e especifique como retornar erros ou resultados parciais.
2. Ensaie o rebalanceamento em ambiente de teste. Mantenha a origem como única autoridade de escrita durante a cópia e sincronização. Reutilize `database-migration` para validar paridade no mesmo ponto lógico e reconciliar alterações e exclusões. Antes de transferir a autoridade, bloqueie escritas antigas no ponto de persistência, confirme a aplicação das alterações até o marco final e valide a integridade. Serialize mudanças que atinjam partições sobrepostas para evitar duas transferências concorrentes.
3. Valide a revisão do mapa no caminho de escrita, inclusive para roteadores e workers desatualizados. Reenvie apenas operações que tenham sido rejeitadas antes de produzir efeito ou cujo resultado tenha sido conciliado. Se o destino já aceitou escritas, pause e reconcilie as alterações antes de devolver a autoridade à origem. Quando essa reconciliação não puder ser confirmada, mantenha o destino como autoridade ou pause as operações afetadas.
4. Teste com carga representativa, incluindo chave quente, consultas entre shards, mapa antigo, falha durante cópia ou corte e reversão após novas escritas. Compare a distribuição de carga e a latência de cauda por shard. Verifique que cada operação teve um único destino de escrita válido, preservou as invariantes e continua visível pelas rotas autorizadas.

Entregue a justificativa da chave, o mapa e o contrato de roteamento, a estratégia de rebalanceamento e os resultados dos testes. Use `distributed-transactions-and-sagas` quando uma operação de negócio exigir coordenação entre fronteiras independentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao escolher a chave de distribuição de uma tabela de pedidos, evite uma chave que concentre tráfego em um shard, defina o roteamento e as consultas entre shards e teste o rebalanceamento com dados de exemplo.

## Skills relacionadas

- [key-value-data-modeling](../key-value-data-modeling/SKILL.md) para modelar dados chave-valor.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
