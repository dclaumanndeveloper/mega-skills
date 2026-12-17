---
name: office-document-accessibility-remediation
description: "Use when auditing or fixing accessibility barriers in existing Word DOCX, Excel XLSX and PowerPoint PPTX files while preserving editable content and functionality. Use para auditar e corrigir acessibilidade de documentos Office editáveis, estilos, tabelas, gráficos, textos alternativos e ordem de leitura para leitores de tela."
---

# Auditoria e correção de acessibilidade em documentos Office

Para recuperar, converter e validar a estrutura de equações acessíveis, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique DOCX, XLSX ou PPTX pelo tipo da parte principal em `[Content_Types].xml` e pela relação de documento em `_rels/.rels`. Confira a extensão. Separe arquivos incompatíveis, protegidos ou assinados para tratamento autorizado. Não execute macros nem atualize vínculos externos.
2. Preserve os originais. Registre revisão, aplicativo, versão, público, tecnologias assistivas e critérios aplicáveis. Inventarie conteúdo, comentários, revisões, fórmulas, vínculos, objetos incorporados e recursos interativos para comparação posterior.
3. Execute o Verificador de Acessibilidade disponível no aplicativo. Inspecione também idioma, estrutura, contraste, dependência de cor, textos alternativos, nomes de links, sequência de leitura e navegação por teclado. Registre a cobertura e os testes indisponíveis.
4. Atribua um ID por achado. Localize a barreira por arquivo e título ou parágrafo, planilha e intervalo, ou slide e objeto. Descreva tarefa afetada, evidência reproduzível e severidade conforme o impacto. Priorize bloqueios de leitura e operação.

Em **modo somente leitura**, preserve arquivos e configurações e grave apenas relatórios. Use `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Trabalhe em cópias versionadas no formato original. Escolha um editor que preserve os recursos inventariados. Se a ferramenta descartar componentes, reverta a cópia e documente a correção manual necessária. Não aceite revisões pendentes automaticamente.
2. No Word, aplique estilos semânticos de título em hierarquia lógica e listas nativas. Marque cabeçalhos de tabelas, confira a sequência de objetos flutuantes e verifique a navegação pelo painel de títulos.
3. No Excel, identifique planilhas e tabelas com nomes claros, explicite cabeçalhos e unidades e sinalize entradas sem depender de cor. Ofereça dados equivalentes para gráficos. Antes de renomear ou desfazer mesclagens, verifique referências, dependências externas e validações.
4. No PowerPoint, dê título único a cada slide, use espaços reservados e ajuste a sequência no painel de ordem de leitura. Preserve a ordem visual das camadas. Confira legendas de mídia, animações e ações no modo de apresentação.
5. Descreva a função das imagens informativas e marque somente elementos decorativos como tal. Corrija contraste e rótulos ambíguos. Teste por teclado e leitor de tela tarefas representativas, como localizar uma seção, identificar a coluna de um valor e percorrer um slide.
6. Reabra cada cópia no aplicativo de destino e repita o verificador. Compare texto, aparência, relações e funcionalidades com a referência. No Excel, confira fórmulas, intervalos nomeados e resultados com as mesmas entradas, distinguindo valores em cache de recálculos. Investigue alterações inesperadas antes da entrega.
7. Reavalie cada ID e registre correções, pendências e limites por arquivo. Sem testes manuais suficientes, mantenha a validação assistiva pendente mesmo que o verificador não aponte erros.

## Entrega

Na implementação, entregue cópias editáveis corrigidas e histórico de alterações. Em auditoria ou revisão, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura.
Em instalação parcial, renderize o Markdown em PDF A4 com resumo, escopo, contagem por severidade, evidências por arquivo, limitações e plano de correção. Confira legibilidade e consistência dos dois arquivos. Se necessário, tente outro renderizador e informe pendências.

### Exemplo

Se uma planilha indicar prejuízo apenas em vermelho, acrescente um indicador textual sem substituir o valor numérico. Confira o anúncio pelo leitor de tela e os totais dependentes.

## Skills relacionadas

- [spreadsheet-modeling-and-automation](../spreadsheet-modeling-and-automation/SKILL.md)
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
