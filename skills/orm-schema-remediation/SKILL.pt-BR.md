---
name: orm-schema-remediation
description: Use when implementing fixes from an orm-schema-validation report covering ORM mappings, missing or pending migrations, and physical database schema drift. Use também para corrigir divergências de mapeamento ORM, migrations pendentes e drift no banco de dados.
---

# Correção de divergências de esquema com ORM

Use o relatório de `orm-schema-validation`. Implemente as alterações de código e migrations justificadas pelas evidências. Registre o que foi validado localmente e o que depende do ambiente.

## 1. Confirmar cada divergência

- Registre a revisão do relatório e a revisão atual. Confirme serviço, ORM e versão, datasource, dialeto, schema e ambiente pelas configurações do projeto. Preserve credenciais e mudanças locais.
- Compare o mapeamento, o histórico versionado e, quando autorizado, o histórico aplicado e o catálogo em leitura. Se a evidência física vier de um dump, registre sua data. Se faltar evidência, peça o artefato necessário e avance com os achados independentes.
- Determine o estado desejado pelas regras de negócio, decisões registradas e contratos da aplicação. Quando houver conflito que exija uma decisão de negócio, registre o ponto e preserve os dados até resolvê-lo.

## 2. Implementar a correção adequada

| Situação confirmada | Ação |
| --- | --- |
| Mapeamento incorreto | Corrija os modelos ou a configuração conforme o contrato do esquema. Verifique os consumidores afetados. |
| Alteração desejada sem migration | Gere uma nova migration usando o fluxo do projeto e revise o DDL para o dialeto detectado. |
| Migration pendente explica a diferença | Use a migration existente. Verifique seus pré-requisitos e registre a ordem de execução. |
| Catálogo diverge do histórico aplicado | Investigue alterações manuais, falhas parciais e alvo incorreto. Se precisar reparar o esquema, preserve o histórico aplicado e prepare uma correção compatível com os estados de origem verificados. |
| Diferença intencional, já corrigida ou sem evidência | Registre o estado e a evidência ou a verificação pendente. |

- Antes de impor restrições ou converter tipos, verifique quais dados existentes são incompatíveis. Use uma regra de tratamento confirmada para preencher ou transformar valores. Quando a regra estiver em aberto, deixe a etapa que depende dela pendente.
- Quando versões da aplicação coexistirem, planeje a ordem entre código, preparação dos dados e restrições. Considere escritas concorrentes, bloqueios, transações suportadas pelo dialeto, recuperação após falha e reversão. Use etapas compatíveis com os estados intermediários.
- Gere os artefatos no repositório. Execute migrations em banco isolado de teste quando disponível. Para aplicar em um banco compartilhado, confirme autorização para o ambiente e verifique as pré-condições naquele alvo.

## 3. Verificar e entregar

- Revise o diff e execute validações do ORM e os testes relevantes. Quando possível, teste a sequência desde um banco vazio e desde o estado anterior representativo. Confira o catálogo e o histórico resultantes com o procedimento de `orm-schema-validation`.
- Resuma cada achado com a causa, a mudança, os arquivos e a evidência de verificação. Indique pré-condições, ordem de implantação, estratégia de recuperação e pendências por ambiente. Diferencie alterações preparadas no repositório de migrations efetivamente aplicadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma coluna ainda aceita nulos e a migration de `NOT NULL` está pendente. Reutilize a migration. Verifique a existência de nulos, confirme a regra de preenchimento e garanta que a aplicação deixe de gravar nulos durante a transição. Teste a sequência em banco isolado e registre o que falta verificar no ambiente alvo.
