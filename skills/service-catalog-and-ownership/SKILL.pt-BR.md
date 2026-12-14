---
name: service-catalog-and-ownership
description: "Use when creating a Git-based service catalog or integrating service ownership with Backstage. Use ao inventariar serviços e responsáveis e validar o catálogo no Git ou no Backstage."
---

# Catálogo de serviços e responsáveis

## Parte 1 — Leitura e planejamento

1. Leia repositórios, configurações de deploy, documentação de arquitetura e fontes de equipes. Inventarie serviços, aplicações e recursos, com nome estável, ciclo de vida, equipe responsável e dependências conhecidas.
2. Confirme a responsabilidade com fontes mantidas pela organização. Registre itens sem responsável confirmado e divergências entre o catálogo, o deploy e o código. Verifique onde estão runbooks, painéis e canais de suporte.
3. Defina a fonte de verdade, os campos obrigatórios, o formato das referências e o processo para criação, transferência e retirada de serviços. Escolha como o Backstage consumirá os descritores quando os dois formatos coexistirem.
4. Entregue o inventário, as lacunas e o plano de adoção. Para pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e validação

1. Para o catálogo em Git, use descritores YAML versionados com identificador, tipo, ciclo de vida, equipe, repositório e relações. Vincule documentação, runbook, painel e suporte quando disponíveis. Valide os arquivos com um esquema compartilhado.
2. Para Backstage, use descritores no formato suportado pela instalação, como catalog-info.yaml. Modele entidades Component, System, API, Resource e Group conforme necessário. Confira namespaces, referências de responsáveis e relações no catálogo processado.
3. Se os dois modos coexistirem, reutilize os descritores compatíveis ou gere uma representação a partir da fonte declarada. Configure ingestão no Backstage pelos mecanismos autorizados na organização. Limite os metadados ao que o público do catálogo pode consultar.
4. Configure validação no CI para esquema, identificadores duplicados e referências ausentes. Confira links acessíveis conforme as permissões do ambiente e registre referências internas cuja disponibilidade não puder ser verificada.
5. Valide um conjunto representativo, incluindo serviço novo, transferência de responsabilidade, dependência removida e entidade retirada. Confira se as atualizações do Git aparecem no Backstage quando integrado.
6. Entregue os descritores, a configuração e as evidências. Documente como adicionar um serviço, corrigir metadados e acompanhar pendências de responsabilidade.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para inventariar os serviços, crie um arquivo de catálogo por serviço no Git com o responsável e as dependências, valide o formato no CI e confirme que cada serviço tem um dono.

## Skills relacionadas

- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) para vincular diagramas e decisões ao catálogo.
- [architecture-tests-and-module-boundaries](../architecture-tests-and-module-boundaries/SKILL.md) para verificar relações entre módulos e serviços.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) para transferir a responsabilidade pelos sistemas.
- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) para responsabilidade por conjuntos de dados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
