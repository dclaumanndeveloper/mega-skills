---
name: key-value-data-modeling
description: "Use when designing or reviewing durable key-value data models from access patterns, including partition and sort keys, pagination, and conditional writes. Use também para modelar e validar bancos chave-valor persistentes com chaves de partição e ordenação, paginação e escritas condicionais."
---

# Modelagem de bancos chave-valor persistentes

Use para desenhar ou revisar dados persistentes cujo acesso principal depende de chaves e intervalos ordenados. Reúna operações e invariantes de negócio, cardinalidade, volume, distribuição da carga e metas de latência por operação.

## Leitura e planejamento

1. Identifique o motor, a versão e a topologia. Confirme na documentação as garantias de durabilidade, consistência de leitura na tabela e nos índices, atomicidade, transações, ordenação e TTL. Registre hipóteses quando ainda não houver motor definido.
2. Monte uma matriz com operação, frequência, filtros, ordenação, chave de acesso, consistência exigida e pior caso de itens ou partições lidos. Cubra busca exata, listagem e escrita. Justifique índices e cópias de dados e defina como mantê-los consistentes.
3. Proponha formatos de chaves com exemplos, separação entre locatários quando aplicável, desempate estável para listas e limites de tamanho. Verifique a distribuição com tráfego enviesado. Compare divisão por faixa temporal ou hash quando houver concentração, incluindo custo de consulta, limite de partições por leitura e impacto sobre invariantes.
4. Defina o escopo atômico de cada escrita e o comportamento de conflitos e repetições. Especifique como reconhecer uma solicitação repetida, tratar a mesma chave com conteúdo diferente e consultar o resultado após timeout. Use a hora do servidor quando a expiração fizer parte de uma regra de negócio. Trate a remoção assíncrona por TTL como limpeza.

No **modo somente leitura**, inspecione configurações, código e métricas acessíveis e entregue a matriz e o plano de validação. Registre achados como `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Implementação e testes

1. Implemente um piloto isolado no motor escolhido com dados sintéticos. Use as operações nativas para leituras e escritas condicionais por existência ou versão. Se uma regra envolver vários itens, preserve-a dentro da unidade atômica suportada ou reveja o modelo.
2. Implemente paginação com cursor vinculado à consulta e ordenação com desempate único. Ao consultar várias partições, preserve o progresso de cada uma e limite a leitura. Documente o que inserções e exclusões entre páginas podem mudar e use snapshot quando exigido e suportado.
3. Valide corrida de escritas, repetição após timeout, chaves duplicadas, atraso dos índices, limites de página e expiração antes da limpeza física. Para uma reserva, por exemplo, verifique que duas escritas simultâneas respeitam o saldo e que captura e expiração resultam em uma única transição válida.
4. Rode carga com distribuição realista e concentração em poucas chaves. Compare latência p95/p99, conflitos, limitação de taxa e custo de leitura com as metas. Se dividir uma chave, repita os testes de consistência, paginação e carga.

## Entrega e limites

Entregue a matriz de acesso, a especificação das chaves e índices, as garantias por operação, o piloto e as evidências dos testes executados. Registre medições pendentes e condições que exigem rever o modelo.

Consulte `../document-database-modeling/SKILL.md` para modelagem de documentos e `../database-sharding-architecture/SKILL.md` para topologia de shards. ### Exemplo

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma tabela de pedidos por cliente, use o cliente como chave de partição e a data com o identificador como chave de ordenação, liste os últimos pedidos com paginação por cursor, use escrita condicional para evitar duplicatas e verifique a distribuição com um cliente que tem milhões de pedidos.

Em instalação parcial, use a documentação do motor e mantenha o piloto restrito ao modelo de chaves.
