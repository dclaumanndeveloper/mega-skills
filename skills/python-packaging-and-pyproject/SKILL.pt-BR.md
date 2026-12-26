---
name: python-packaging-and-pyproject
description: "Use when creating, fixing, or publishing a Python package or project configuration: pyproject.toml metadata, build backend, dependencies and extras, src layout, entry points, lockfiles, wheels and sdists, and release to an index (e.g. migrate setup.py to pyproject, pip install fails, ModuleNotFoundError after install, publish to PyPI). Use para criar, corrigir ou publicar um pacote ou projeto Python: metadados do pyproject.toml, backend de build, dependências e extras, layout src, pontos de entrada, lockfiles, wheels e sdists e publicação em um índice (p. ex.: migrar setup.py para pyproject, pip install falha, ModuleNotFoundError após instalar, publicar no PyPI)."
---

# Empacotamento Python e pyproject

Para desenvolvimento na linguagem Python, tipagem e async, use [python-development-and-typing](../python-development-and-typing/SKILL.md).

Esta skill trata de **como um projeto Python é descrito, construído e instalado**. Use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para política de versões e changelogs, [dependency-update-automation](../dependency-update-automation/SKILL.md) para manter dependências atualizadas, [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) para a procedência dos artefatos publicados e [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para o ambiente de desenvolvimento.

## Parte 1 — Leitura e planejamento

1. Identifique se o projeto é biblioteca, aplicação ou CLI e quais versões de Python ele suporta. Liste os arquivos atuais: `pyproject.toml`, `setup.py`, `setup.cfg`, `requirements*.txt`, `MANIFEST.in`, lockfiles e a ferramenta que gerencia os ambientes (pip, uv, Poetry, PDM, Hatch).
2. Reproduza o problema em um ambiente virtual limpo: instale o pacote a partir de um wheel construído, não da árvore de código-fonte, e importe-o. Muitos `ModuleNotFoundError` e arquivos de dados ausentes só aparecem assim.
3. Leia os metadados: nome, origem da versão, `requires-python`, dependências com limites inferiores razoáveis, dependências opcionais (extras), expressão de licença, pontos de entrada (`[project.scripts]`) e a descoberta de pacotes e arquivos de dados.
4. Confira o layout. Prefira o layout `src/` para que os testes importem o pacote instalado e não o diretório de trabalho. Anote qualquer import que só funcione por causa do diretório atual ou de edições em `sys.path`.

Em **modo somente leitura**, entregue os achados no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e deixe o projeto intacto.

## Parte 2 — Implementação e validação

1. Declare o projeto na tabela padrão `[project]` e indique o backend em `[build-system]` (`requires` e `build-backend`). Escolha um único backend e mantenha as configurações de ferramentas em `[tool.*]`. Remova a lógica do `setup.py` que não é mais necessária e mantenha um shim somente se alguma ferramenta exigir.
2. Restrinja as dependências ao que o código precisa. Bibliotecas usam intervalos para conviver com outros pacotes. Aplicações fixam versões exatas por meio de um lockfile ou de um arquivo de requisitos compilado com hashes. Coloque dependências de desenvolvimento, teste e documentação em extras ou grupos de dependências, não nas dependências de execução.
3. Declare explicitamente os dados do pacote e os pontos de entrada e mantenha a versão em uma única fonte da verdade, estática ou derivada de uma tag.
4. Construa com `python -m build` e inspecione o conteúdo do sdist e do wheel. Rode `twine check` e confirme a licença, a renderização do README e a exclusão de testes, segredos e arquivos grandes.
5. Teste o wheel em um ambiente novo em cada versão de Python suportada, incluindo os pontos de entrada de linha de comando. Execute isso no CI em uma matriz.
6. Publique pelo CI com publicação confiável do índice ou um token restrito, nunca com a senha pessoal. Publique primeiro em um índice de teste, crie a tag da versão e registre como retirar (yank) uma versão com defeito.

## Entrega

Entregue o `pyproject.toml` e as mudanças relacionadas, a evidência de build e instalação em ambiente limpo, a matriz de versões de Python suportadas, a política de dependências (intervalos ou lock) e os passos de publicação com reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma biblioteca importa normalmente no repositório, mas gera `ModuleNotFoundError` após `pip install`. Mova o código para `src/`, declare os pacotes no `pyproject.toml`, construa o wheel, liste o conteúdo, instale-o em um ambiente virtual novo e rode os testes contra essa instalação no CI.

## Skills relacionadas

- [native-language-bindings-and-ffi](../native-language-bindings-and-ffi/SKILL.md) para fronteiras de ABI nativa entre linguagens.

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para números de versão e notas de lançamento.
- [dependency-update-automation](../dependency-update-automation/SKILL.md) para atualizações automáticas de dependências.
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) para assinatura e procedência dos artefatos construídos.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para ambientes consistentes no local e no CI.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
