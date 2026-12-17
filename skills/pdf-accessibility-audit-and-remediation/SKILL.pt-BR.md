---
name: pdf-accessibility-audit-and-remediation
description: "Use when auditing or remediating existing PDFs for PDF/UA and applicable WCAG 2.2 criteria, including scanned pages, tag trees, tables and interactive forms. Use para auditar e corrigir acessibilidade de PDFs existentes, OCR, tags, ordem de leitura, tabelas e formulários para leitores de tela."
---

# Auditoria e correção de acessibilidade em PDFs

## Parte 1 — Análise e planejamento

1. Identifique documento, revisão, fonte editável, idioma, público e tecnologias assistivas de destino. Preserve o original. Registre versão do PDF, assinaturas digitais e restrições de edição. Não contorne proteções nem envie dados a serviços externos sem autorização.
2. Confirme a meta PDF/UA-1 (PDF 1.7) ou PDF/UA-2 (PDF 2.0) e a compatibilidade das ferramentas. Avalie separadamente os critérios aplicáveis das WCAG 2.2 com orientação WCAG2ICT. Justifique exclusões e registre o nível solicitado.
3. Inventarie páginas digitais, digitalizadas e mistas. Compare imagem, texto extraído e leitura assistiva. Procure texto ausente, duplicado ou ilegível, mapeamento Unicode incorreto e OCR que altere números, acentos ou símbolos.
4. Inspecione título, idioma e mudanças de idioma, árvore de tags, hierarquia de títulos, listas, colunas, notas, figuras, contraste e ampliação. Percorra tabelas, links, anotações e campos por teclado. Diferencie ordem de leitura e ordem de tabulação.
5. Execute PAC ou veraPDF com perfil compatível no original e guarde os resultados no relatório. Registre ID, arquivo, página física e rótulo, objeto ou caminho da tag, critério, impacto e passos de reprodução. Indique cobertura e páginas não avaliadas. Priorize bloqueios de leitura, preenchimento e acesso à informação essencial.

Em **modo somente leitura**, grave apenas relatórios. Não aplique OCR nem salve alterações no documento. Use `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Corrija na fonte e reexporte quando possível. Caso contrário, edite uma cópia versionada com ferramenta que preserve tags e campos. Para documentos assinados, mantenha a versão oficial intacta e identifique a cópia derivada e eventual necessidade de nova assinatura.
2. Aplique OCR no idioma correto apenas às regiões necessárias. Confira o resultado contra a imagem, remova duplicações e associe o texto à estrutura lógica. Preserve conteúdo digital válido e evite rasterizar o documento inteiro.
3. Repare a sequência semântica, títulos, parágrafos, listas, links e idiomas. Marque decoração como artefato. Escreva alternativas conforme a função das figuras e forneça descrição detalhada ou tabela equivalente para gráficos complexos.
4. Estruture tabelas com Table, TR, TH e TD. Associe cabeçalhos por escopo ou IDs e referências conforme a complexidade. Vincule controles à estrutura, defina nomes acessíveis e confira valores, estados, obrigatoriedade, erros e sequência de foco.
5. Repita a validação na cópia com o mesmo perfil. Registre versões, perfil, falhas e itens manuais. Teste com leitor de tela e teclado a navegação por títulos, células e campos. Preencha dados fictícios sem enviar formulários reais. Confira contraste e legibilidade com ampliação.
6. Reabra a cópia e compare conteúdo, aparência, links e comportamento dos campos com o original. Reavalie os achados por ID. Separe corrigidos, pendentes e não testados. Sem cobertura manual e técnica suficiente, mantenha a conformidade em aberto.

## Entrega

Na implementação, entregue a cópia corrigida e o histórico de alterações. Em revisão ou auditoria, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura.
Em instalação parcial, renderize o Markdown em PDF A4 com escopo, resumo, contagem por severidade, evidências por página, limites e plano de correção. Confira leitura, tabelas e consistência dos dois arquivos. Se falhar, tente outro renderizador e informe pendências.

### Exemplo

Se o leitor anunciar valores de uma tabela sem o nome da coluna, corrija as associações de cabeçalho e percorra células em linhas diferentes para confirmar o contexto.

## Skills relacionadas

- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
