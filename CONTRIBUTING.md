# Contributing / Contribuindo

English first, Portuguese below. / Inglês primeiro, português abaixo.

## English

Thanks for helping make this the most complete, reliable skill collection for AI agents. Quality matters more than count: an agent only benefits from a skill if it picks the right one and the steps hold up.

### Before you propose a new skill

1. Search the catalog (`README.md`) and read the `SKILL.md` of the closest candidates, **including other categories**.
2. Compare when each is used, its goal, flow and deliverables.
3. If the proposal overlaps an existing skill, **extend that skill** or consolidate the related ones. Create a new skill only for a gap with its own scope.
4. In the pull request, list the skills you compared and the gap that justifies the new one (the PR template asks for it).

### Skill format

- Folder `skills/<kebab-case-name>/` with a `SKILL.md`.
- Frontmatter has only `name` (equal to the folder) and `description` (an English "Use when..." sentence followed by a Portuguese "Use para/ao/..." sentence, at most 1024 characters).
- Body: intro, reading and planning, implementation and validation, deliverable, one worked example, related skills, and the partial-install fallback line. See any recent skill as a model.

### Checks

```bash
python3 scripts/check-conventions.py
```

The same script runs in CI. It checks the format, links between skills, orphans, and that the README index and counts match the folders. Add your skill's row to the right area table in `README.md` and link it from at least one related skill.

Add at least one nonempty realistic `test` query per skill in each of English and Portuguese in `evals/retrieval-queries.tsv`. Do not copy descriptions or recycle development queries as test cases. Verify coverage and ranking separately with:

```bash
python3 -B evals/test_retrieval_coverage.py
python3 scripts/retrieval-eval.py --split test --min-top3 0.90 --per-language --require-coverage
```

The coverage gate rejects a new skill with either language missing, even if overall top-3 stays above 90%.

### Reporting problems

Open an issue for a wrong or outdated step, a description that makes agents pick the wrong skill, or two skills that overlap. Use the templates.

## Português

Obrigado por ajudar a tornar esta a coleção de skills mais completa e confiável para agentes de IA. Qualidade importa mais que quantidade: a skill só ajuda se o agente a escolher certo e se os passos se sustentarem.

### Antes de propor uma skill nova

1. Pesquise o catálogo (`README.md`) e leia o `SKILL.md` das candidatas mais próximas, **inclusive de outras categorias**.
2. Compare quando cada uma é usada, seu objetivo, fluxo e entregáveis.
3. Se a proposta sobrepuser uma skill existente, **amplie essa skill** ou consolide as relacionadas. Crie uma nova somente para uma lacuna com escopo próprio.
4. No PR, liste as skills comparadas e a lacuna que justifica a nova (o modelo de PR pede isso).

### Formato

- Pasta `skills/<nome-em-kebab-case>/` com um `SKILL.md`.
- O cabeçalho tem só `name` (igual à pasta) e `description` (uma frase em inglês "Use when..." seguida de uma em português "Use para/ao/...", com até 1024 caracteres).
- Corpo: introdução, leitura e planejamento, implementação e validação, entrega, um exemplo, skills relacionadas e a linha de instalação parcial. Use qualquer skill recente como modelo.

### Verificações

```bash
python3 scripts/check-conventions.py
```

O mesmo script roda no CI. Ele confere o formato, os links entre skills, órfãs e se o índice e as contagens do `README.md` batem com as pastas. Adicione a linha da sua skill na tabela da área certa e referencie-a em ao menos uma skill relacionada.

Adicione ao menos um pedido realista não vazio no split `test` por skill, em inglês e português, em `evals/retrieval-queries.tsv`. Não copie a descrição nem reutilize pedidos de desenvolvimento como testes. Verifique cobertura e ranking separadamente:

```bash
python3 -B evals/test_retrieval_coverage.py
python3 scripts/retrieval-eval.py --split test --min-top3 0.90 --per-language --require-coverage
```

O gate de cobertura reprova novas skills sem teste nos dois idiomas, mesmo se o top-3 global continuar acima de 90%.
