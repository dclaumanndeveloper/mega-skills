# Regras do repositório

## Criação de skills

Antes de criar uma skill, pesquise o catálogo e leia os `SKILL.md` das candidatas, inclusive em outras categorias. Compare quando cada uma é usada, seu objetivo, fluxo e entregáveis. Se a proposta duplicar ou sobrepor responsabilidades existentes, amplie a skill que já cobre o assunto ou consolide as relacionadas. Crie uma skill somente quando houver uma lacuna com escopo próprio. Registre no PR ou na entrega quais candidatas foram comparadas e qual lacuna justifica a criação.

Consulte o [guia do catálogo](README.md#adicionar-uma-skill) antes de alterar o inventário. Mantenha 100% de cobertura de recuperação bilíngue: toda skill canônica precisa de ao menos um pedido plausível no split `test` em inglês e outro em português. Valide com `python3 scripts/retrieval-eval.py --split test --min-top3 0.90 --per-language --require-coverage`. Não confunda cobertura com acerto de ranking nem teste comportamental.

## Entrega de revisões e auditorias completas

Entregue o relatório técnico consolidado em Markdown e PDF seguindo o formato definido na [skill de revisão de projetos](skills/project-review-router/SKILL.pt-BR.md). A regra vale também quando uma auditoria completa for executada diretamente por uma skill. O modo somente leitura permite gravar os artefatos do relatório no destino de saída.
