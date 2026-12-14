---
name: database-modeling
description: Use when designing a relational database from requirements, documenting an existing schema, or generating an ER diagram, data dictionary, or database DDL. Use também para modelar banco relacional, documentar esquema existente, gerar diagrama ER, dicionário de dados ou DDL.
---

# Modelagem e diagramação de banco de dados

Identifique o escopo, as fontes disponíveis e o SGBD com sua versão, quando conhecidos. Use o fluxo correspondente ao pedido. Quando o pedido cobrir o estado atual e uma proposta, entregue um diagrama para cada estado e descreva as mudanças entre eles.

## Detectar o dialeto pela URL

Quando houver uma URL de conexão do banco alvo, detecte o dialeto pelo esquema da URL, localmente e sem abrir uma conexão. Ignore o sufixo do driver para esquemas no formato `dialeto+driver`. Em URLs JDBC, use o prefixo após `jdbc:`.

| Esquema ou prefixo | Dialeto |
| --- | --- |
| `postgres:`, `postgresql:`, `jdbc:postgresql:` | PostgreSQL |
| `mysql:`, `jdbc:mysql:` | MySQL |
| `mariadb:`, `jdbc:mariadb:` | MariaDB |
| `sqlite:`, `jdbc:sqlite:` | SQLite |
| `sqlserver:`, `mssql:`, `jdbc:sqlserver:` | SQL Server |
| `oracle:`, `jdbc:oracle:` | Oracle |

Se a URL estiver ausente ou usar um esquema genérico, consulte o adaptador e a configuração do projeto. Se as evidências forem conflitantes ou insuficientes, peça o SGBD antes de gerar SQL específico. Use a versão registrada no projeto ou nos metadados disponíveis para recursos que dependam dela. Registre apenas o dialeto e a origem da detecção no relatório. Preserve o sigilo da URL e de suas credenciais.

## Modelar a partir de requisitos

1. Identifique entidades, regras de negócio, operações frequentes e ciclo de vida dos dados. Registre pressupostos e questões em aberto que afetem o modelo.
2. Defina atributos, chaves primárias, chaves estrangeiras e cardinalidade mínima e máxima nos dois sentidos. Modele relações N:N com tabelas associativas e defina como impedir duplicatas quando a regra exigir.
3. Especifique tipos, nulabilidade, valores padrão, unicidade, restrições e ações referenciais conforme as regras de negócio. Use consultas e caminhos de acesso previstos para justificar índices.

## Documentar um banco existente

1. Use metadados do catálogo em leitura quando houver acesso autorizado ao ambiente solicitado. Use DDL, dumps de estrutura, migrations e definições do ORM para complementar a documentação ou quando o catálogo estiver indisponível. Registre ambiente, revisão e fontes disponíveis.
2. Confirme restrições físicas no catálogo ou no DDL pertinente. Quando a evidência vier de migrations, identifique o que elas declaram e indique se a aplicação no ambiente foi confirmada. Identifique relações declaradas apenas no ORM ou inferidas pelo código.
3. Derive as cardinalidades das restrições verificadas. Uma FK anulável admite zero ou um pai por filho. Sem uma restrição adicional, o pai pode ter zero ou mais filhos quando a FK também admite duplicatas. Registre divergências entre fontes e informações que ficaram sem confirmação.

## Entregar e verificar

- Gere um diagrama entidade-relacionamento em Mermaid com `erDiagram`, os nomes das entidades, suas chaves e as cardinalidades. Identifique relações inferidas na legenda ou no texto. Confira consistência com o dicionário e valide a renderização quando houver um renderizador disponível.
- Inclua um dicionário de dados com tabela, finalidade, coluna, tipo, nulabilidade, valor padrão, chaves e restrições conforme as fontes disponíveis. Documente índices e ações referenciais quando relevantes.
- Para um modelo novo, inclua SQL de criação quando o dialeto estiver definido. Crie tabelas referenciadas antes das FKs ou adicione as FKs em etapa posterior. Se o dialeto estiver em aberto, entregue o modelo e indique a informação necessária para gerar o SQL. Para um banco existente, trate o DDL documentado e o SQL proposto como artefatos distintos.
- Se houver proposta para um banco existente, descreva as pré-condições e a ordem da migração. Para mudanças em restrições, identifique registros incompatíveis, proponha tratamento para aprovação e indique como verificar os dados antes de aplicar a restrição. Entregue o SQL como artefato. A execução em um banco requer autorização para aquele ambiente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

O DDL indica que `item.pedido_id` é uma FK anulável e admite duplicatas. A chave primária de ITEM é independente. No diagrama atual, use `PEDIDO |o..o{ ITEM : agrupa`. Cada item pode ter de zero a um pedido e cada pedido pode ter zero ou mais itens. Se só houver migrations e ORM disponíveis, informe quais fontes sustentam o diagrama e que a estrutura implantada permanece sem verificação.

Se a proposta torna o vínculo obrigatório, use `PEDIDO ||..o{ ITEM : agrupa` no diagrama proposto. Identifique itens sem pedido e defina com o responsável como tratá-los. Verifique que cada vínculo aponta para um pedido válido antes de aplicar `NOT NULL`.
