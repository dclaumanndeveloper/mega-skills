---
name: frontend-design
description: "Use when creating a frontend from scratch or refining an existing interface that feels generic, visually repetitive, or disconnected from its users, content, and brand (e.g. UI looks generic, build a distinctive interface, polished responsive design, redesign a dashboard or landing page). Use também para criar ou refinar interfaces frontend com identidade visual, acessibilidade e responsividade (p. ex.: interface com cara genérica, criar uma interface marcante, design responsivo e profissional, redesenhar painel ou landing page). Use para melhorar o design de um site sem personalidade visual."
---

# Design de frontend com identidade

Crie ou refine interfaces a partir da tarefa principal, do conteúdo e da identidade do produto. Use esses três elementos para decidir composição, tipografia, densidade, cor e mídia.

## 1. Entender a interface

- Identifique público, tarefas principais, volume e variação dos dados, telas envolvidas e ação que precisa ficar mais evidente em cada tela. Use conteúdo representativo, inclusive nomes longos, traduções e volumes extremos quando relevantes.
- Em uma interface existente, percorra o fluxo e inventarie ações, navegação, permissões, estados e feedback. Identifique tipografia, tokens, imagens, ícones, tom de voz e componentes que expressam a marca. Use o sistema visual e os componentes existentes quando atenderem à tarefa.
- Em uma interface nova, defina uma direção visual a partir do produto: escala tipográfica, ritmo, contraste, densidade e tratamento de mídia. Implemente primeiro o fluxo principal com conteúdo representativo e use suas decisões para orientar as outras telas.

## 2. Escolher composição e conteúdo

| Necessidade | Decisão de design |
| --- | --- |
| Comparar registros por atributos comuns | Use tabela quando as colunas ajudarem a comparar. Ajuste a prioridade dos campos em telas estreitas. |
| Navegar por itens com imagem ou ação própria | Use cartões se cada item precisar de uma unidade visual. |
| Ler uma sequência, histórico ou lista de ações | Use linhas, agrupamento e divisórias conforme a densidade. |
| Distinguir estado que afeta uma decisão | Use texto claro e tratamento visual proporcional à importância. |
| Explicar um produto, lugar ou processo | Use mídia pertinente quando ela acrescentar informação. |

- Faça a hierarquia funcionar por posição, alinhamento, espaçamento e contraste. Revise repetições de cartões, gradientes, sombras, cantos exagerados, padrões idênticos de seção e badges. Mantenha os elementos que comunicam agrupamento, estado, interação ou identidade.
- Use títulos e rótulos com o vocabulário do produto. Remova subtítulos que repetem o título, marcadores decorativos e texto promocional genérico. Preserve instruções, validações e feedback necessários ao fluxo.
- Se a tela precisar de imagens, priorize ativos do projeto e use imagens realistas quando fizerem sentido para o conteúdo. Defina recorte, proporção e texto alternativo conforme o papel da imagem.

## 3. Implementar e verificar

- Use a stack do projeto. Preserve os fluxos existentes, incluindo destinos de navegação, filtros, ordenação, permissões e ações. Implemente estados de carregamento, vazio, erro e sucesso que se apliquem, com uma forma de recuperação quando houver erro.
- Confira semântica, rótulos, contraste, foco visível, ordem do teclado e redução de movimento. Garanta que cor e ícones tenham apoio textual quando carregarem informação essencial.
- Valide o fluxo principal no navegador e confira tamanhos estreitos e largos com conteúdo representativo. Em um refinamento, compare as mesmas telas e ações antes e depois. Verifique legibilidade, quebra de texto, overflow, estados e uso por teclado. Informe o que foi verificado e o que ficou pendente.

## Entrega

Entregue a interface implementada, as decisões de composição e identidade visual, as verificações em tamanhos de tela e acessibilidade e o que não foi verificado.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para redesenhar a interface de um painel de faturas com design responsivo, descubra se a tarefa principal é comparar valores e vencimentos ou abrir documentos específicos. Se a comparação dominar, agrupe os filtros perto de uma tabela com valores alinhados e destaque legível para faturas vencidas. Conserve tipografia, tom e cores da marca. Em uma tela estreita, mantenha visíveis os campos decisivos e preserve o acesso aos demais detalhes. Confira abertura da fatura, filtros e estados de carregamento, vazio e erro.

## Skills relacionadas

- [ui-prototyping-and-design-handoff](../ui-prototyping-and-design-handoff/SKILL.md) para o caminho da ideia ao design aprovado.
- [interactive-data-tables-and-grids](../interactive-data-tables-and-grids/SKILL.md) Implementa tabelas interativas, seleção entre páginas e ações em lote.
- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md) Implementa formulários em etapas com ramificações, rascunho e retomada.
- [ui-motion-and-transitions](../ui-motion-and-transitions/SKILL.md) Implementa animações de interface acessíveis e interrompíveis.
- [ui-microcopy-and-messaging](../ui-microcopy-and-messaging/SKILL.md) Define e valida rótulos, mensagens de erro, feedback e confirmações.
- [Roteamento e navegação web](../frontend-routing-and-navigation/SKILL.md)
- [Arrastar e soltar acessível](../accessible-drag-and-drop/SKILL.md)
- [Instalação e atualização de PWAs](../pwa-installation-and-updates/SKILL.md)
- [Desenvolvimento de editores de texto rico](../rich-text-editor-development/SKILL.md)
- [Paletas de comandos e atalhos de teclado](../command-palette-and-keyboard-shortcuts/SKILL.md)
- [Layouts de impressão pelo navegador](../browser-print-layouts/SKILL.md)
- [Players web acessíveis de áudio e vídeo](../accessible-web-media-player/SKILL.md)
- [Upload de arquivos na interface](../frontend-file-upload-experience/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
