---
name: data-journalism-and-investigative-reporting
description: "Use when reporting a public-interest story from open data, investigating leads and tracing published figures to reproducible calculations. Use para produzir jornalismo de dados e reportagens investigativas com bases públicas, apuração de pistas, verificação de números e metodologia reproduzível."
---

# Jornalismo de dados e reportagens investigativas

## Parte 1 — Análise e planejamento

1. Transforme o tema em uma pergunta de interesse público. Delimite população, território, período, unidade de análise e comparação. Registre a hipótese, explicações alternativas e quais evidências poderiam refutá-la. Planeje a narrativa sem antecipar a conclusão.
2. Localize fontes primárias pertinentes, como IBGE, DATASUS e Portal da Transparência. Confira o responsável, dicionário, cobertura, atualização, revisões, licença e critérios de coleta. Verifique se fontes aparentemente distintas derivam da mesma base.
3. Planeje a apuração em uma matriz `ID | afirmação a testar | fonte e versão | filtro | cálculo | evidência independente | contraponto | estado`. Identifique documentos e entrevistas necessários para interpretar anomalias. Registre lacunas sem inventar números, respostas ou citações.
4. Avalie subnotificação, atrasos, mudanças de classificação, diferenças territoriais e risco de reidentificação. Defina agregações e supressão de grupos pequenos conforme o contexto. Separe arquivos internos de dados publicáveis e proteja fontes confidenciais.

Em **modo somente leitura**, examine os materiais disponíveis e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere bases, contate terceiros ou publique.

## Parte 2 — Apuração e validação

1. Automatize a coleta de arquivos públicos e APIs oficiais respeitando limites e paginação. Registre URL sem credenciais, parâmetros, data, versão, contagem e SHA-256. Preserve os originais permitidos e interrompa conclusões dependentes de páginas ausentes ou extrações incompletas.
2. Em script ou notebook versionado, normalize datas, moedas, unidades e códigos geográficos. Distinga zeros de ausências. Teste a cardinalidade das junções e compare contagens, chaves sem correspondência e totais antes e depois de cada cruzamento.
3. Calcule tendências e taxas com denominadores compatíveis. Investigue valores atípicos nos documentos de origem e teste recortes alternativos. Refaça os números centrais por outro método e confronte-os com totais oficiais. Explique incertezas e não atribua causalidade ou irregularidade apenas por associação.
4. Redija a reportagem vinculando cada número ao ID da matriz, à tabela e à etapa do cálculo. Diferencie fatos, interpretações e questões abertas. Prepare perguntas para as partes citadas e só envie com autorização. Registre respostas documentadas e mantenha alegações sem confirmação fora da manchete.
5. Produza gráficos, mapas e infográficos interativos conforme a pauta. Identifique fonte, data, unidade, escala e dados ausentes. Confira limites geográficos, filtros e valores contra as tabelas. Ofereça alternativas textuais, tabelas acessíveis e versões estáticas para o PDF.
6. Reexecute a análise em ambiente limpo com dependências e comandos registrados. Confronte manchete, texto, gráficos e planilhas após arredondamentos. Revise riscos de identificação, inclusive em mapas, abas ocultas e arquivos incorporados. Corrija divergências e documente revisões antes de publicar com autorização.

## Entrega

Entregue reportagem em HTML, Markdown e PDF, tabelas publicáveis em CSV e XLSX, matriz de evidências e instruções de reprodução com código e fontes permitidas. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e indique falhas, restrições e verificações pendentes.

### Exemplo

Para investigar uma alta nos gastos municipais com transporte escolar, compare valores corrigidos pela inflação por aluno atendido. Confira se a cobertura mudou e consulte os contratos antes de interpretar a diferença.

## Skills relacionadas

- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [data-quality-validation](../data-quality-validation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
