---
name: reproducible-development-environments
description: "Use when standardizing native or containerized development environments. Use ao configurar ambientes reproduzíveis em Windows, macOS e Linux ou com Dev Containers e Docker Compose."
---

# Ambientes de desenvolvimento reproduzíveis

## Parte 1 — Leitura e planejamento

1. Leia os manifests, lockfiles, scripts, configuração do CI e documentação de instalação. Identifique runtimes, compiladores, ferramentas, serviços locais, portas, migrações e dados de exemplo.
2. Registre os sistemas operacionais, shells e arquiteturas suportados. Compare os ambientes nativo, em contêiner e de CI. Identifique diferenças de versões, permissões, caminhos, variáveis e dependências instaladas globalmente.
3. Defina a origem de cada versão e lista de dependências, os pré-requisitos mínimos e os comandos de configuração, execução e teste. Documente quais credenciais são opcionais ou necessárias e como fornecê-las sem versioná-las.
4. Entregue o inventário, os passos manuais que podem ser automatizados e os critérios de validação a partir de um clone limpo. Em pedidos de revisão, encerre após o diagnóstico.

## Parte 2 — Implementação e testes

1. Reutilize os gerenciadores e comandos do projeto. Declare versões de ferramentas em arquivos versionados e instale dependências com o lockfile. Alinhe as versões usadas localmente, nos contêineres e no CI quando a stack permitir.
2. Para configuração nativa, verifique as ferramentas, versões e mensagens de falha em Windows, macOS e Linux conforme o suporte definido. Automatize passos repetíveis com os shells existentes e valide caminhos com espaços e diferenças de permissões. Trate WSL como uma opção explícita quando aplicável.
3. Para contêineres, configure Dev Containers e Docker Compose conforme os serviços necessários. Declare versões de imagens, usuário de desenvolvimento, volumes e portas. Use verificações de saúde e aguarde os serviços necessários antes de executar migrações ou testes.
4. Forneça um exemplo de configuração com valores de desenvolvimento e indique como injetar segredos. Separe bancos, volumes e credenciais locais dos ambientes compartilhados. Use dados de exemplo e torne a configuração inicial repetível sem duplicá-los.
5. Valide a partir de um clone limpo. Execute a configuração inicial e repita-a, inicie a aplicação, verifique a conexão com os serviços e execute os testes básicos. Confira portas ocupadas e dependências ausentes. Registre quais plataformas foram testadas e quais ficaram pendentes.
6. Documente o caminho do clone à primeira execução, como atualizar dependências e como parar os serviços. Explique quais comandos de limpeza removem dados locais antes de indicar seu uso.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um projeto que "só roda na minha máquina", fixe as versões no lockfile e no `.tool-versions`, descreva um contêiner de desenvolvimento com o banco e as migrações, documente um único comando para configurar, rodar e testar e valide em um sistema limpo e na CI.

## Skills relacionadas

- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md) para configuração de workspaces e alinhamento com CI.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) para o onboarding que depende desse ambiente.
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) para declaração de dependências Python, lockfiles e instalações limpas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
