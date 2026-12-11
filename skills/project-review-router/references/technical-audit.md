# Layout de relatório técnico / Technical audit layout

Use the consolidated Markdown report as the input. With Pandoc, a fenced div with class `.finding` creates a finding block. An inline span with classes `.badge .high` adds a textual badge. Severity classes are `.critical`, `.high`, `.medium` and `.low`. Use `.metadata` for date, revision and scope, and `.confidential` for a confidentiality note when applicable.

Use o Markdown consolidado como entrada. No Pandoc, um bloco delimitado com a classe `.finding` agrupa o achado. Um trecho com as classes `.badge .high` acrescenta o rótulo textual. Use `.metadata` para data, revisão e escopo e `.confidential` para o aviso de confidencialidade quando aplicável.

```markdown
# Revisão técnica do projeto

[2026-12-11 · main · revisão somente leitura]{.metadata}

## Resumo

| Severidade | Novos | Total aberto |
| --- | ---: | ---: |
| Alta | 1 | 1 |

## Achados

::: {.finding}
### [Alta]{.badge .high} OPS-01 — Falhas de processamento sem alerta

**Skill** — incident-monitoring-setup

**Evidência** — A fila de processamento não tem alerta de atraso.

**Estado** — Confirmado por leitura da configuração.

**Ação** — Alertar pelo tempo da mensagem mais antiga e validar em homologação.
:::

## Skills e limites

A configuração foi revisada. A entrega de alertas em execução ficou pendente.
```

The following commands use Pandoc and WeasyPrint as local tools. Run them from a directory containing the Markdown and the bundled CSS, with approved local assets. The intermediate HTML can be stored in a temporary directory if the stylesheet is available there.

Os comandos abaixo usam Pandoc e WeasyPrint localmente. Execute-os em um diretório que contenha o Markdown e o CSS, com recursos locais aprovados. O HTML intermediário pode ficar em um diretório temporário se a folha de estilos estiver disponível nele.

```sh
pandoc -f markdown-raw_html-raw_tex -t html5 --standalone \
  -M lang=pt-BR -M pagetitle="Revisão técnica do projeto" --css=technical-audit.css relatorio.md -o relatorio.html
weasyprint relatorio.html relatorio.pdf
```

Check the PDF page size, readable text, table pagination, and preservation of each finding ID. Check the rendered pages before delivering the Markdown and PDF.

Confira o tamanho das páginas, a legibilidade, a paginação das tabelas e a presença dos identificadores de achados. Inspecione as páginas renderizadas antes de entregar o Markdown e o PDF.
