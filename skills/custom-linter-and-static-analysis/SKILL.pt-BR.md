---
name: custom-linter-and-static-analysis
description: "Use when authoring custom linter plugins, AST diagnostics and safe autofixes for project-specific coding rules. Use para criar regras personalizadas de análise estática, plugins de lint e correções automáticas seguras com testes."
---

# Linters personalizados e análise estática

Para um pipeline de tradução completo que emite código executável em vez de diagnósticos de lint, use [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md).

Para integrar análise e navegação aos editores via LSP, use [language-server-development](../language-server-development/SKILL.md).

## Parte 1 — Análise e planejamento

1. Detecte linguagens, versões, parsers, configurações herdadas, workspaces, editor, hooks e CI. Execute o linter atual sem correções e registre o volume inicial por regra e caminho. Prefira configurar uma regra existente quando ela cobrir o requisito.
2. Identifique violações recorrentes e descreva para cada regra o contrato, exemplos válidos e inválidos, escopo, severidade, exceções justificadas, responsável e critérios de adoção. Separe regras arquiteturais de preferências de estilo.
3. Escolha a ferramenta pela capacidade instalada. Para ESLint, confira parser e configuração plana. Para Biome, confirme suporte da versão a plugins GritQL e diagnósticos. Não prometa correção ou acesso a tipos sem suporte. Use analisadores nativos em outras linguagens.
4. Defina quando a árvore sintática (AST) basta e quando resolver símbolos, tipos, aliases ou dependências transitivas. Liste arquivos gerados, casos ambíguos e limitações. Estime falsos positivos em uma amostra revisada.

Em **modo somente leitura**, preserve código e configuração e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Implemente visitantes de AST com opções validadas, ID estável, localização precisa, explicação e alternativa. Para limites de camadas, mapeie origem e destino e teste imports, reexportações e carregamentos dinâmicos conforme o escopo declarado.
2. Restrinja autofix a transformações locais com semântica preservada. Mantenha comentários, escopo e ordem de efeitos. Para troca de APIs ou mudança de camada ambígua, apresente diagnóstico e proposta para revisão humana.
3. Teste casos positivos e negativos, aliases, nomes semelhantes, comentários, strings e exceções. Compare a saída exata e execute a correção duas vezes. Reanalise a AST e rode compilação e testes do consumidor. Bloqueie ciclos e correções conflitantes.
4. Configure VS Code, hook de pré-commit e CI com a mesma versão e configuração. Evite reescrever alterações não preparadas no hook. Comece com avisos, meça custo e falsos positivos e bloqueie novas violações conforme a política aprovada.
5. Para distribuir um plugin npm, declare versões compatíveis do linter em peerDependencies, documente a configuração e teste o pacote em projeto limpo. Use release-versioning-and-publishing para publicação autorizada. Versione mudanças de severidade e forneça instruções de reversão.

## Referência executável

Na pasta scripts da skill, com Node.js 24, rode `npm ci --ignore-scripts` e `npm test`. O exemplo privado usa ESLint 10 e configuração plana. Detecta referências ESM estáticas a @app/db em controllers JS e MJS e normaliza escapes em caminhos ASCII internos. Não resolve aliases de projeto, CommonJS ou imports dinâmicos.

## Entrega

Entregue plugin, configuração, testes, matriz de cobertura e instruções de integração. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga os critérios acima e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Informe falhas e testes pendentes.

### Exemplo

Se um controller importar @app/db diretamente, sinalize o import e indique a camada de serviço. Não invente um serviço nem substitua automaticamente uma chamada de banco.

## Skills relacionadas

- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
