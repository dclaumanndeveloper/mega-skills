---
name: graph-data-modeling-and-queries
description: "Use when designing graph data models or validating multi-hop queries with cycles, multiple paths, or high-degree nodes. Use ao modelar bancos de grafos ou testar consultas que percorrem relações."
---

# Modelagem e consultas em bancos de grafos

## Parte 1 — Leitura e diagnóstico

1. Escolha as perguntas que dependem de percorrer relações. Compare o custo e a clareza de um grafo com o modelo atual e registre quais consultas justificam a mudança. Defina se o grafo será fonte oficial ou uma visão derivada e, nesse caso, indique a origem e a defasagem aceitável.
2. Para grafos de conhecimento, modele entidades e relações a partir de uma ontologia simples e versionada (tipos, relações permitidas e sinônimos), registre a fonte e a data de cada fato, resolva entidades duplicadas e, quando usado com busca em documentos (RAG), recupere o subgrafo relevante e cite as fontes dos fatos. Mapeie tipos de nó e aresta, identidade estável, propriedades, direção e cardinalidade. Defina quando relações paralelas representam fatos distintos. Registre como tratar ciclos, registros ausentes, alterações e exclusões.
3. Especifique o contrato das consultas. Declare ponto inicial, tipos e direções permitidos, profundidade máxima e se o resultado representa nós únicos, caminhos ou menor distância. Defina desempate, política para resultados truncados e limites de tempo e expansão. Documente o escopo autorizado de nós, arestas e propriedades. Em modo somente leitura, entregue o modelo, as consultas propostas e os testes.

## Parte 2 — Implementação e validação

1. Implemente um grafo piloto com o motor disponível. Use chaves e restrições de unicidade compatíveis com as identidades definidas. Garanta que a reexecução da carga ou sincronização não duplique nós ou arestas e preserve a distinção entre relações legítimas e duplicatas. Para grafos derivados, valide a representação de alterações, exclusões e referências ausentes.
2. Implemente a consulta a partir de um ponto inicial seletivo. Limite profundidade e expansão e aplique filtros de tipo, direção e acesso durante a travessia. Separe as regras de visita usadas para alcançar nós das usadas para enumerar caminhos. Quando a consulta se limitar aos nós alcançáveis, devolva cada destino uma vez mesmo se houver vários caminhos válidos. Explique a cobertura quando um limite operacional for atingido.
3. Compare com um conjunto pequeno de resultados conhecidos. Por exemplo, teste um produto que pode ser alcançado por dois caminhos a partir do mesmo fornecedor, um ciclo, um nó desconectado e um caminho imediatamente além do limite. Inclua um nó de alto grau e verifique que dados fora do escopo não aparecem nos resultados nem por caminhos intermediários.
4. Confira o plano e as métricas em dados representativos, incluindo fan-out, latência e linhas intermediárias. Meça o efeito de índices, filtros e limites. Use `entity-resolution-and-record-linkage` para definir identidades entre fontes e `database-performance-optimization` para aprofundar o diagnóstico de desempenho.

Entregue o modelo de nós e arestas, o contrato de travessia, as consultas piloto ou propostas e os resultados dos testes funcionais e de desempenho.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para recomendar produtos comprados por quem comprou o mesmo item, modele clientes, produtos e compras como nós e arestas, parta de um cliente específico, limite a profundidade a dois saltos, trate nós muito conectados e compare o resultado com uma amostra conhecida e com a consulta relacional.
