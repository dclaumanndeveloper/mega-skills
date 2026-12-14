---
name: orm-schema-validation
description: Use when validating ORM models, checking database migrations, or investigating schema drift between an application and a relational database. Use também para validar modelos ORM, conferir migrations e auditar divergências de esquema no banco.
---

# Validação de esquema com ORM

Detecte os ORMs e valide o esquema de cada serviço ou módulo. Entregue um relatório com evidências, impacto e limitações. Use operações de leitura e verificações locais adequadas à versão instalada.

## 1. Detectar ORM e escopo

- Inspecione manifestos, lockfiles, configurações, modelos e diretórios de migrations. Cruze dependências com a configuração e o uso no código para confirmar quais ORMs estão ativos. Identifique as versões resolvidas quando disponíveis.
- Em monorepos, repita a detecção por serviço. Inclua todos os schemas, datasources ou aliases de banco dentro do escopo. Vincule cada um aos modelos, ao histórico de migrations, ao dialeto e ao ambiente correspondentes. Registre vínculos ambíguos.
- Para ORMs com convenções diferentes, siga a documentação da versão detectada. Preserve credenciais e registre somente identificadores de ambiente e de conexão que possam ser divulgados.

| ORM ou integração | Evidências comuns |
| --- | --- |
| Prisma | Dependências Prisma, `prisma.config.*`, arquivos de schema e migrations configuradas |
| TypeORM | Dependência `typeorm`, DataSources, entidades e migrations |
| Django | Dependência Django, apps instalados, modelos, migrations e aliases de banco |
| SQLAlchemy e Alembic | Modelos mapeados, metadados, configuração Alembic e revisões |
| Eloquent | Dependências Laravel ou Illuminate, modelos, configuração de banco e migrations |
| Entity Framework Core | Referências EF Core, classes DbContext, migrations e snapshots |

## 2. Comparar as fontes

1. Valide a configuração e o mapeamento com os recursos locais do ORM. Compare modelos com o estado esperado após as migrations, incluindo SQL manual e objetos gerenciados fora do ORM. Diferencie restrições físicas, regras do ORM e valores padrão aplicados pela aplicação. Um validador de modelos ou um detector de migrations faltantes verifica apenas a etapa correspondente.
2. Quando houver acesso autorizado, consulte o catálogo e o histórico de migrations em leitura. Compare o catálogo com o estado esperado para as migrations efetivamente aplicadas. Trate migrations pendentes como diferenças de versão. Registre alterações no catálogo que o histórico aplicado não explica como divergências físicas. Se o histórico estiver incompleto, indique a incerteza.
3. Compare nomes físicos mapeados, tabelas, colunas, tipos, precisão, nulabilidade, valores padrão, chaves, ações referenciais, unicidade e índices. Considere equivalências do dialeto. Classifique diferenças intencionais quando houver evidência da decisão.
4. Quando só houver um dump, vincule a comparação à data e ao ambiente do dump. Se o esquema físico estiver indisponível, conclua a comparação local e marque a verificação do banco como pendente. Mantenha a validação em modo de leitura. Ferramentas que sincronizam o esquema, aplicam migrations ou precisam escrever em um banco auxiliar ficam fora desse fluxo.

## 3. Entregar o relatório

Comece com a revisão do código, os ORMs detectados, o escopo por serviço e as fontes verificadas. Reporte cada divergência no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, detalhando serviço, ambiente, schema, objeto, valor esperado e observado. Informe as verificações executadas e o que ficou pendente, sem alterar modelos ou gerar migrations.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Um serviço Prisma tem dois schemas e o dump homologado mostra uma coluna ausente. Verifique qual arquivo e histórico correspondem ao schema da coluna. Se a migration que adiciona a coluna está pendente, registre a diferença como migration pendente. Se o histórico indica que ela foi aplicada e o catálogo continua sem a coluna, registre a divergência física e cite as duas evidências. Sem evidência do ambiente de produção, registre a comparação apenas para homologação.

## Skills relacionadas

- [database-modeling](../database-modeling/SKILL.md) para modelar o banco antes de validar o ORM.
- [dotnet-csharp-development](../dotnet-csharp-development/SKILL.md) para Entity Framework Core e outras práticas de acesso a dados em .NET.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
