---
name: framework-scaffolding-and-project-generators
description: "Use when building a create-* project generator for a framework with npm create, starter templates, feature selection and clean install tests. Use para criar instaladores de frameworks e geradores de projetos com templates, opções interativas e inicialização por um comando."
---

# Instaladores de frameworks e geradores de projetos

## Parte 1 — Análise e planejamento

1. Inspecione manifestos, exports, exemplos, workspaces, lockfiles e CI para detectar arquitetura, versões de Node, comandos e API pública do framework. Gere aplicações consumidoras com a versão publicada ou pacote local informado.
2. Defina nome e escopo do instalador, comando de entrada e matriz de compatibilidade entre gerador, templates e framework. Para um pacote sem escopo, `npm create meu-framework@latest` resolve `create-meu-framework`. Confirme titularidade antes de distribuir.
3. Planeje um template mínimo funcional e módulos opcionais para JavaScript ou TypeScript, banco, ORM, autenticação, Docker, testes e CI/CD. Para cada escolha, liste arquivos, dependências, scripts, pré-requisitos e combinações incompatíveis.
4. Defina perguntas, valores padrão, opções de linha de comando, modo não interativo, simulação e política de conflitos. Especifique quando instalar dependências e inicializar Git. Não altere repositórios existentes sem autorização.

Em **modo somente leitura**, preserve o projeto e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Crie o pacote `create-*` com executável em bin, cabeçalho `#!/usr/bin/env node`, permissão de execução e templates incluídos em files. Resolva recursos a partir do pacote instalado e destinos a partir do diretório de chamada.
2. Implemente perguntas interativas e opções equivalentes para automação. Sem terminal, valide opções sem aguardar entrada. Resolva o plano antes de escrever. Em `--dry-run`, liste arquivos, conflitos e comandos sem efeitos colaterais.
3. Valide nome, destino e caminhos dos templates. Bloqueie travessia, links que escapem do destino e sobrescritas silenciosas. Gere em área temporária e confirme antes de substituir arquivos. Em cancelamento ou falha, remova apenas artefatos criados pela execução.
4. Combine módulos de forma determinística. Gere package.json, configurações, ponto de entrada, README e .env.example sem segredos. Valide arquivos ocultos no pacote. Use dependências compatíveis e não execute migrações em bancos reais.
5. Respeite a escolha explícita entre npm, Yarn, pnpm e Bun. Na ausência dela, confira gerenciador de origem, packageManager e lockfile. Resolva conflitos antes de instalar. Passe argumentos sem interpolar comandos de shell. Ofereça `--no-install` e `--no-git` e informe como retomar uma instalação interrompida.
6. Execute `npm pack --json` e teste o executável do arquivo .tgz em ambiente limpo fora do workspace. Configure CI para Windows, Linux e macOS. Cubra gerenciadores suportados, JS e TS, opções incompatíveis, cancelamento, pastas com espaços e reexecução em diretório ocupado.
7. Instale, compile, teste e inicie aplicações geradas. Confira a resposta esperada e encerre os processos. Verifique que recursos desativados não deixaram imports ou dependências. Registre cenários não executados.
8. Configure publicação automática do gerador no npm com release-versioning-and-publishing. A cada atualização do framework, revalide os templates, versione o gerador quando alterado e teste o canal next antes de promover para latest. Não modifique projetos já gerados.

## Entrega

Entregue pacote, templates, matriz de compatibilidade, comandos de uso, workflow e evidências. Em instalação parcial, configure CI com evento protegido autorizado, testes, publicação do mesmo pacote validado via OIDC quando disponível e conferência da versão e do canal. Sem autorização, use apenas `npm publish --dry-run`.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router ou renderize localmente com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas.

### Exemplo

Para um gerador com suporte a TypeScript, teste `npm create meu-framework@latest loja -- --template ts --no-git`. Confira se o projeto compila e se o instalador respeitou a opção de não iniciar Git.

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [cli-design-and-development](../cli-design-and-development/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
