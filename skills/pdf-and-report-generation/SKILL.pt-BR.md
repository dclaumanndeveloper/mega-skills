---
name: pdf-and-report-generation
description: "Use when generating PDFs or printable reports from application data: templates, layout, fonts, pagination, accessibility (tagged PDF), performance, security, and testing of the output. Use para gerar PDFs ou relatórios imprimíveis a partir de dados da aplicação: modelos, layout, fontes, paginação, acessibilidade (PDF com tags), desempenho, segurança e testes da saída."
---

# Geração de PDFs e relatórios

Esta skill trata de **produzir documentos a partir de dados**. Para relatórios em Word (.docx) e planilhas (.xlsx) formatadas, aplica-se o mesmo fluxo com uma biblioteca da stack: separe dados e modelo, escape o conteúdo dinâmico, evite fórmulas e macros vindas de entrada não confiável (injeção em células que começam com `=`, `+`, `-` ou `@`), defina estilos e cabeçalhos acessíveis e valide a abertura nos aplicativos de destino. Extração de dados de PDFs fica em `../document-extraction-and-validation/SKILL.md`, exportação de CSV e XLSX em `../bulk-data-import-and-export/SKILL.md`, certificados de cursos em `../learning-credential-issuance/SKILL.md`, entrega por e-mail em `../transactional-notifications-and-delivery/SKILL.md` e jobs assíncronos em `../scheduled-jobs-and-background-processing/SKILL.md`.

Para auditar e corrigir a estrutura de acessibilidade de um PDF existente, use [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o documento: finalidade, público, volume, formato (PDF, PDF/A para arquivamento, impressão), idioma, tamanho de página e se precisa ser acessível ou assinado.
2. Revise a abordagem: HTML para PDF (navegador headless), biblioteca de layout, motor de relatórios ou serviço externo. Avalie a fidelidade da impressão, o suporte a fontes e quebras de página, a manutenção do modelo e o custo de recursos.
3. Revise o conteúdo dinâmico: tabelas longas e quebra de página, cabeçalhos e rodapés, numeração, imagens, gráficos, caracteres especiais e idiomas com escrita diferente, formatos de data, número e moeda por localidade e dados ausentes.
4. Revise a segurança: injeção de HTML ou de conteúdo do usuário no modelo (XSS e SSRF no renderizador, que busca recursos remotos), acesso ao documento gerado (links com expiração e autorização por usuário), dados pessoais no arquivo e nos metadados e retenção.
5. Revise a operação: geração pesada fora da requisição, fila e limites de tempo e memória, repetição segura (idempotência) e armazenamento.

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem gerar documentos reais.

## Parte 2 — Implementação e validação

1. Separe dados, modelo e renderização. Embuta as fontes, defina CSS de impressão ou o layout da biblioteca e trate a quebra de página de tabelas e de blocos.
2. Escape todo conteúdo dinâmico, desative ou restrinja o acesso de rede do renderizador (conforme `../injection-and-ssrf-prevention/SKILL.md`) e execute-o isolado, com limites de tempo e memória.
3. Gere em segundo plano para documentos grandes, com status e nova tentativa seguras, e armazene com acesso autorizado e expiração.
4. Para acessibilidade, produza PDF com tags, ordem de leitura, texto alternativo e idioma definido, e valide com um verificador de PDF acessível quando o documento for público.
5. Teste a saída: comparação visual com referência, documentos com muitos dados, textos longos, caracteres especiais, falta de dados, vários idiomas e concorrência, e meça o tempo e a memória.

## Entrega

Entregue o modelo, o gerador, os testes (incluindo os casos extremos), as medidas de desempenho, os controles de segurança e acessibilidade e o que não foi verificado em visualizadores ou impressoras específicos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um relatório mensal com tabelas longas, renderize o HTML em um navegador headless sem acesso de rede, repita o cabeçalho da tabela em cada página, gere em uma fila, entregue por link autenticado com expiração e teste com 5 mil linhas e nomes com acentos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
