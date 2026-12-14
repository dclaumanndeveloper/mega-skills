---
name: data-product-ownership-and-data-mesh
description: "Use when treating datasets as products with owners, consumers, and quality commitments: data product definition, ownership by domain, service levels, discoverability, versioning, and federated governance (data mesh). Use ao tratar conjuntos de dados como produtos com donos, consumidores e compromissos de qualidade: definição de produto de dados, responsabilidade por domínio, níveis de serviço, descoberta, versionamento e governança federada (data mesh)."
---

# Produtos de dados e responsabilidade por domínio

Esta skill trata de **quem responde por um conjunto de dados e o que promete aos consumidores**. O contrato técnico entre produtor e consumidor fica em [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md), a linhagem e o catálogo em [data-lineage-catalog](../data-lineage-catalog/SKILL.md), as métricas de negócio em [analytics-semantic-layer](../analytics-semantic-layer/SKILL.md), a qualidade em [data-quality-validation](../data-quality-validation/SKILL.md), o acesso em [analytics-data-access-governance](../analytics-data-access-governance/SKILL.md) e a propriedade de serviços em [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Levante os conjuntos de dados usados por mais de uma equipe: quem produz, quem consome, para quê, com que frequência e quem corrige quando está errado. Dados sem dono conhecido ou com muitos consumidores informais são os primeiros candidatos.
2. Verifique a dor atual: tickets de dados errados ou atrasados, tabelas duplicadas pelas equipes, tempo para um analista achar e entender um dado, e dependência de uma equipe central de dados como gargalo.
3. Avalie a maturidade das equipes de domínio: se têm capacidade de operar pipelines e responder por qualidade, e o que precisa de uma plataforma comum (armazenamento, orquestração, catálogo, observabilidade) para que isso seja viável.
4. Escolha poucos produtos de dados iniciais, com consumidores reais e valor claro, em vez de converter tudo de uma vez.

Em **modo somente leitura**, entregue os achados sobre propriedade e consumo de dados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Defina cada produto de dados com nome, finalidade, dono (uma pessoa ou equipe), consumidores conhecidos, esquema e significado de cada campo, granularidade, frequência de atualização e os usos não suportados.
2. Estabeleça o nível de serviço: atualidade (até quando os dados do dia estarão prontos), completude, exatidão, disponibilidade e prazo de resposta a problemas. Meça com verificações automáticas, conforme [data-quality-validation](../data-quality-validation/SKILL.md), e publique o resultado junto do produto.
3. Publique em um catálogo pesquisável com descrição, dono, esquema, exemplos de uso, linhagem, classificação de sensibilidade e como pedir acesso, conforme [data-lineage-catalog](../data-lineage-catalog/SKILL.md).
4. Versione as mudanças com contrato e aviso: mudanças compatíveis seguem normalmente; as incompatíveis exigem nova versão, período de convivência e comunicação aos consumidores, conforme [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md).
5. Defina a governança federada: padrões mínimos comuns (nomes, classificação, qualidade, segurança e privacidade) aplicados por automação, com decisões de domínio nas mãos das equipes. Evite um comitê que aprove tudo.
6. Acompanhe o uso e o valor: consumidores ativos, tempo de descoberta, incidentes por produto e satisfação dos consumidores, e aposente produtos sem uso com aviso e prazo.

## Entrega

Entregue o inventário e a priorização de produtos de dados, a definição de cada produto (dono, esquema, nível de serviço), as publicações no catálogo, a política de versões, os padrões de governança automatizados e as métricas de uso e de qualidade.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para a tabela de pedidos usada por finanças, marketing e logística, nomeie uma equipe dona, publique o esquema e a promessa de atualização até as 6h, valide as promessas todo dia e avise os consumidores 30 dias antes de qualquer mudança incompatível.

## Skills relacionadas

- [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md) para o contrato técnico entre produtor e consumidor.
- [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para catálogo e linhagem dos produtos.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) para o registro de donos de serviços e sistemas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
