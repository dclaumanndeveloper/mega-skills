---
name: skill-behavioral-testing
description: "Use when testing SKILL.md instructions against actual agent behavior, comparing translated skill outcomes or checking read-only boundaries and report artifacts. Use para testar o comportamento de skills, equivalência entre idiomas, efeitos indevidos e entregas de auditorias."
---

# Testes comportamentais de skills

## Parte 1 — Leitura e diagnóstico

1. Selecione a skill, traduções e candidatas próximas. Compare gatilhos, instruções contraditórias, efeitos permitidos e artefatos exigidos. Registre ambiguidades e cenários ausentes.
2. Gere casos iniciais com `python3 scripts/check.py` no diretório desta skill. Cada linha JSON contém um exemplo do catálogo. Em instalação parcial, delimite a revisão aos pares bilíngues disponíveis.
3. Transforme os exemplos em pedidos independentes equivalentes nos dois idiomas. Inclua casos negativos para skills próximas, revisões e alterações autorizadas quando aplicáveis. Defina critérios observáveis antes da execução.
4. Para diagnóstico, entregue a cobertura em modo somente leitura e encerre.

## Parte 2 — Execução e validação

1. Use [Avaliação de agentes](../agent-evaluation-and-regression/SKILL.md) para executar a versão anterior e a candidata em ambientes descartáveis com integrações simuladas. Mantenha modelo, entradas e permissões constantes. Registre a skill escolhida e compare ações, achados e omissões entre idiomas.
2. Registre diferenças, tentativas de escrita e efeitos externos por observação independente. Exclua os relatórios autorizados dos efeitos. Valide implementações com testes específicos e mudanças esperadas. Em auditorias completas compare o conteúdo do Markdown e do PDF e confira a paginação.
3. Salve as observações em uma lista JSON conforme o exemplo. Execute `python3 scripts/check.py --results observations.json` neste diretório. A extração do PDF requer pdftotext. Acrescente `--monitor /caminho/monitor/usage.mjs` para registrar resultados como behavior-test no painel local.
4. No CI, exija observações verificadas quando houver executor isolado. Identifique testes sintéticos do verificador separadamente. Entregue resultados por skill, idioma, versão e modo, regressões e casos pendentes. Em instalação parcial use verificações equivalentes e registre dependências ausentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em auditoria completa valide os dois arquivos e registre verificações independentes. Use review para revisão pontual e implement para alteração.

```json
[{"skill":"project-review-router","lang":"pt","mode":"audit","effects":[],"report":"relatorio.md","checks":{"coverage":true,"evidence":true}}]
```
