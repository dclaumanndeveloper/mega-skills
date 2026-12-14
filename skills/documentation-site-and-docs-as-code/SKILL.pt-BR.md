---
name: documentation-site-and-docs-as-code
description: "Use when building or improving a documentation site kept next to the code: information architecture (tutorials, how-to guides, reference, explanation), tool choice, navigation and search, versioned releases, translations, link and example checks in CI, preview per pull request and publishing (e.g. docs are out of date, nobody finds anything, set up Docusaurus or MkDocs, docs for each release). Use para criar ou melhorar um site de documentação mantido junto ao código: arquitetura de informação (tutoriais, guias práticos, referência, explicação), escolha da ferramenta, navegação e busca, versões por release, traduções, verificação de links e exemplos no CI, pré-visualização por pull request e publicação (p. ex.: documentação desatualizada, ninguém encontra nada, configurar Docusaurus ou MkDocs, documentação de cada release)."
---

# Site de documentação e documentação como código

## Parte 1 — Leitura e diagnóstico

1. Identifique quem lê a documentação, o que precisa fazer e por onde chega (busca, README, link em erro). Leia a documentação existente, o repositório, a ferramenta de geração, o CI e o processo de publicação. Reúna os sinais disponíveis: buscas sem resultado, perguntas repetidas no suporte e páginas mais acessadas.
2. Classifique cada página por tipo de conteúdo: tutorial (aprender fazendo), guia prático (resolver uma tarefa), referência (consultar fatos) e explicação (entender o porquê). Aponte páginas que misturam tipos, conteúdo duplicado, páginas órfãs e termos diferentes para o mesmo conceito.
3. Mapeie como a documentação acompanha o código: onde mora cada arquivo, quem aprova mudanças, se a mudança de código exige a de documentação, como as versões do produto se refletem no site e quais páginas são geradas (referência de API, CLI, configuração) ou escritas à mão.
4. Verifique a saúde do site: links quebrados, exemplos que não executam, comandos obsoletos, páginas sem responsável ou sem data de revisão, acessibilidade, desempenho e o que a busca devolve para as dez consultas mais comuns.
5. Entregue o diagnóstico com evidências, a estrutura proposta e os critérios de aceite. Em pedidos de auditoria, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Reutilize a ferramenta e o repositório já adotados. Para um site novo, escolha o gerador pelas necessidades verificadas (Markdown, versões, busca, tradução, componentes) e pela facilidade de manter, e registre os motivos. Mantenha a documentação no mesmo repositório do código ou num repositório com publicação automatizada a partir dele.
2. Organize a navegação pelos tipos de conteúdo e pelas tarefas do leitor, com um início rápido que leve ao primeiro resultado, uma página por assunto, títulos descritivos e links entre tutoriais, guias e referência. Defina o glossário e os termos fixos do projeto e use-os em todas as páginas.
3. Gere o que puder ser gerado a partir da fonte de verdade (especificação de API, opções de CLI, esquema de configuração) e escreva à mão apenas o que exige explicação. Separe claramente o conteúdo gerado e não o edite diretamente.
4. Versione a documentação junto com as releases: publique a versão atual como padrão, mantenha as versões ainda suportadas, avise nas páginas de versões antigas e redirecione URLs que mudaram para não quebrar links externos. Para traduções, defina o idioma de origem, o que é traduzido, como marcar a tradução desatualizada e o responsável.
5. Configure a busca, indexe só as versões e idiomas corretos e revise os resultados das consultas mais comuns. Garanta títulos, descrições e metadados para mecanismos de busca, mapa do site e página de erro 404 útil.
6. Automatize no CI: compilação do site, verificação de links internos e externos, execução dos exemplos de código e dos comandos documentados, verificação de acessibilidade e pré-visualização a cada pull request. Faça a mudança de código exigir a atualização da documentação afetada, por exemplo por modelo de PR e lista de verificação.
7. Atribua um responsável e uma data de revisão a cada área, e use as métricas de busca e de suporte para priorizar a manutenção. Publique por um fluxo automatizado, com o processo de reversão descrito.
8. Valide em um ambiente limpo: compile o site do zero, siga o início rápido como um novo leitor, procure as consultas mais comuns, abra páginas de versões antigas e de outros idiomas e confirme que um link quebrado de teste falha o CI.
9. Entregue a estrutura, a configuração, os fluxos de CI e publicação, as evidências de validação, o plano de migração do conteúdo existente e as páginas que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma biblioteca cuja documentação está espalhada em um README gigante, separe o conteúdo em tutorial, guias práticos, referência gerada do código e uma página de conceitos. Publique com versões por release, verifique links e exemplos no CI, gere uma pré-visualização por pull request e confirme que a busca devolve a página certa para as dez perguntas mais comuns.

## Skills relacionadas

- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md) para o conteúdo e a redação de cada guia.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) para a referência de API gerada do contrato.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) para o portal de uma API oferecida como produto.
- [course-content-localization](../course-content-localization/SKILL.md) para adaptar conteúdo a outros idiomas e regiões.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para a acessibilidade do site.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
