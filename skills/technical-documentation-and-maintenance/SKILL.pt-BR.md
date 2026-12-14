---
name: technical-documentation-and-maintenance
description: "Use when writing, auditing, or maintaining technical documentation for installation, contribution, and project maintenance, including governance files of open source projects. Use ao criar ou revisar documentação técnica, com guia de estilo e glossário, e validar instruções com o projeto, incluindo arquivos de governança de projetos de código aberto."
---

# Documentação técnica e guias de manutenção

## Parte 1 — Leitura e diagnóstico

1. Identifique o público, as tarefas que precisa realizar e as versões e plataformas cobertas. Leia os guias, scripts, manifests, arquivos de configuração e verificações do CI relevantes.
2. Para documentação nova, mapeie o caminho do leitor desde os pré-requisitos até o resultado esperado. Para guias existentes, identifique comandos obsoletos, referências quebradas, passos implícitos e divergências com o código. Registre arquivo, evidência e impacto para cada achado.
3. Defina a estrutura, a fonte de verdade de instruções repetidas e as verificações que podem ser executadas. Em pedidos de auditoria, encerre com o relatório e as correções propostas.

## Parte 2 — Implementação e validação

1. Crie ou atualize guias de instalação, contribuição e manutenção conforme o escopo. Organize por tarefa e explicite pré-requisitos, diretório de execução, configuração, comandos e resultado esperado.
2. Reutilize scripts e convenções do projeto. Preserve instruções ainda válidas e a voz do autor ao editar guias existentes. Vincule a fonte de verdade para evitar duplicação. Use valores fictícios em exemplos de credenciais e dados.
3. Valide instalação e primeiros passos em um clone limpo ou ambiente isolado, usando os comandos publicados. Confira exemplos, caminhos, âncoras, links e resultados. Registre as plataformas verificadas e os passos que dependem de acesso ou infraestrutura indisponível.
4. Em projetos de código aberto, confirme os arquivos de governança: licença do próprio projeto (escolhida com os requisitos de dependências, conforme `../dependency-license-compliance/SKILL.md`), `CONTRIBUTING`, código de conduta, política de segurança (`SECURITY`, conforme `../coordinated-vulnerability-disclosure/SKILL.md`), modelos de issue e de PR, `CODEOWNERS` (conforme `../sensitive-code-ownership/SKILL.md`) e o processo de triagem, de revisão e de lançamento. Não escolha licença nem assuma direitos autorais pelo usuário: apresente as opções e decisões a confirmar.
5. Para manutenção, valide procedimentos rotineiros em ambiente apropriado e descreva pré-condições, efeitos e verificações de sucesso. Quando a tarefa incluir automação, integre verificações de referências e exemplos ao CI existente.
6. Padronize a redação: defina um guia de estilo curto e um glossário com os termos fixos do projeto, escreva em voz ativa e frases curtas, um passo por instrução, comece pelo que o leitor quer fazer e evite jargão sem definição. Antes de publicar, revise com uma lista: público e objetivo claros, pré-requisitos, comandos testados, termos consistentes, links válidos, exemplos com dados fictícios e acessibilidade (títulos, texto alternativo, contraste).
7. Para artigos técnicos ou científicos, estruture o texto em problema, método, resultados e limitações, cite as fontes de forma verificável, forneça dados, código e versões para reprodução, separe o que foi medido do que é opinião e peça revisão a alguém que não participou do trabalho.
8. Entregue os guias, o resumo das mudanças e as evidências por tarefa. Registre as limitações de verificação e onde atualizar instruções quando scripts ou versões mudarem.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao revisar o guia de instalação, execute cada comando em um clone limpo, corrija os passos obsoletos e as referências quebradas, centralize as instruções repetidas em uma fonte única, adicione os pré-requisitos que faltavam e valide o primeiro exemplo de ponta a ponta.

## Referência e skills relacionadas

- [Anthropic Skills — Doc Coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) para estruturar o conteúdo em torno das necessidades do leitor.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para instalação reproduzível.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) para diagramas e decisões arquiteturais.
- [editorial-content-production](../editorial-content-production/SKILL.md) para conteúdo editorial além de documentação técnica.
- [documentation-site-and-docs-as-code](../documentation-site-and-docs-as-code/SKILL.md) para o site de documentação, a navegação, as versões e a publicação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
