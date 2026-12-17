---
name: spreadsheet-modeling-and-automation
description: "Use when designing, auditing or automating spreadsheets in Excel or Google Sheets: model structure with separate inputs, calculations and outputs, formulas and named ranges, data validation, protection, error checking, version control, and scripted automation with Apps Script or office scripts (e.g. the sheet is slow and full of errors, formula breaks when rows are added, audit a financial model, automate a recurring report). Use para projetar, auditar ou automatizar planilhas no Excel ou no Google Sheets: estrutura do modelo com entradas, cálculos e saídas separados, fórmulas e intervalos nomeados, validação de dados, proteção, verificação de erros, controle de versão e automação com Apps Script ou scripts do Office (p. ex.: planilha lenta e cheia de erros, fórmula quebra ao inserir linhas, auditar um modelo financeiro, automatizar um relatório recorrente)."
---

# Modelagem e automação de planilhas

Para auditar e corrigir a acessibilidade de arquivos Office existentes, use [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Identifique o propósito da planilha, quem a usa, quais decisões depende dela e quão crítico é o resultado, como um relatório financeiro, uma previsão ou um controle operacional. Registre o ambiente (Excel, Google Sheets), a versão, o volume de dados e se há compartilhamento e edição simultânea.
2. Mapeie a estrutura: abas, intervalos de entrada, cálculos e saídas, fontes externas (importações, conexões, outras planilhas) e dependências entre abas. Procure números fixos dentro de fórmulas, células mescladas em áreas de dados, intervalos com limites fixos, referências circulares, fórmulas inconsistentes na mesma coluna e dados misturados com formatação e comentários.
3. Verifique a qualidade dos dados e das fórmulas: tipos de dados (texto contra número e data), valores duplicados e em branco, erros ocultos por tratamentos como `SEERRO`, funções voláteis e de pesquisa que tornam a planilha lenta, e totais que não conferem com a fonte. Reconcilie os principais resultados com uma fonte independente.
4. Avalie o risco operacional: controle de acesso, quem pode alterar fórmulas, ausência de histórico, cópias divergentes por e-mail, dados pessoais ou sensíveis e dependência de uma pessoa que conhece o arquivo.
5. Entregue o diagnóstico com evidências por célula ou intervalo, a prioridade dos achados e os critérios de aceite. Em pedidos de auditoria, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Reestruture o modelo em camadas: abas de entradas e premissas (com unidades e fonte), abas de cálculo e abas de saída e relatórios. Cada valor tem um lugar único, sem constantes escondidas em fórmulas, e as entradas ficam visíveis e identificadas por formatação consistente.
2. Use tabelas estruturadas e intervalos nomeados em vez de referências de células soltas, para que as fórmulas acompanhem a inserção de linhas e colunas. Padronize fórmulas por coluna, substitua pesquisas lentas por funções adequadas (por exemplo, `XLOOKUP` ou `INDEX`/`MATCH` em vez de pesquisas repetidas), evite funções voláteis e matrizes em excesso e documente as premissas.
3. Valide a entrada: listas suspensas, restrições de tipo e de intervalo, mensagens de erro claras e verificações de consistência (somas de controle, saldos que fecham, contagens de linhas). Mostre os erros em vez de escondê-los e crie uma aba ou área de verificações que sinalize quando algo não confere.
4. Proteja o que importa: bloqueie as células de fórmulas e abra apenas as de entrada, controle quem edita, mantenha uma única versão compartilhada com histórico de alterações e registre mudanças relevantes. Para modelos críticos, adote revisão por uma segunda pessoa e, se possível, mantenha a lógica em um repositório com testes, em vez de apenas na planilha.
5. Automatize com os recursos da plataforma: Apps Script ou scripts do Office para tarefas repetitivas, atualização e consolidação de dados, geração e envio de relatórios, com gatilhos agendados, tratamento de erros, registro de execuções e credenciais fora do código, conforme [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md). Para grandes volumes ou lógica complexa, mova o processamento para um banco de dados ou script e deixe a planilha como camada de apresentação.
6. Teste com casos conhecidos: calcule um cenário à mão, altere cada entrada principal e confira a saída, insira e remova linhas, teste valores extremos, em branco e inválidos, e confirme que a automação é idempotente e trata falhas parciais. Compare o resultado final com a fonte original.
7. Entregue a planilha reestruturada, a documentação (propósito, entradas, premissas, como atualizar), as verificações embutidas, os scripts, as evidências dos testes e o que permanece como risco aceito.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um modelo de orçamento que quebra ao inserir linhas, mova as premissas para uma aba de entradas, converta os dados em uma tabela estruturada com intervalos nomeados, substitua constantes dentro das fórmulas por referências, adicione uma verificação de que os totais batem com o razão e proteja as células de fórmulas.

## Skills relacionadas

- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md) para importar e exportar CSV e XLSX em lote.
- [data-quality-validation](../data-quality-validation/SKILL.md) para validar a qualidade dos dados.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) para gráficos e painéis a partir dos dados.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) para relatórios gerados a partir da planilha.
- [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md) para valores monetários e arredondamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
