---
name: ui-prototyping-and-design-handoff
description: "Use when moving from idea to interface design: wireframes, clickable prototypes, design review, and handing designs to engineering with specs, states, and assets. Use para ir da ideia ao desenho da interface: wireframes, protótipos clicáveis, revisão de design e entrega do design para a engenharia com especificações, estados e recursos."
---

# Prototipagem de interfaces e entrega de design

Esta skill trata do **caminho entre a ideia e o desenho aprovado**. A identidade visual e a implementação ficam em [frontend-design](../frontend-design/SKILL.md), o sistema de componentes em [design-system-and-component-library](../design-system-and-component-library/SKILL.md), o teste com pessoas em [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md), a acessibilidade em [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) e o estado e a busca de dados em [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o problema e a tarefa do usuário que a tela resolve, o público, as restrições (plataformas, dispositivos, prazo, sistema de design existente) e o que seria uma boa solução, antes de desenhar.
2. Mapeie o fluxo: de onde o usuário vem, o caminho principal e as alternativas, as decisões, os pontos de erro e o estado final. Liste as telas e os estados de cada uma (vazio, carregando, erro, sucesso, sem permissão, muitos dados).
3. Escolha a fidelidade pela pergunta que o protótipo precisa responder: esboço ou wireframe para estrutura e fluxo, protótipo clicável para testar a navegação e design de alta fidelidade para validar o visual e a implementação.
4. Reaproveite o sistema de design existente (componentes, espaçamento, tipografia, cores) e registre o que precisa de componente novo, para não criar variações sem necessidade.

Em **modo somente leitura**, entregue os achados sobre um design ou uma entrega existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Comece com wireframes de baixa fidelidade, discuta a estrutura e o fluxo com quem decide e com a engenharia, e só depois invista em fidelidade alta. Trabalhe com conteúdo real ou realista, não com texto de preenchimento.
2. Monte um protótipo clicável do fluxo principal e teste com algumas pessoas reais, conforme [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md), antes de implementar. Corrija os problemas de maior impacto e repita.
3. Desenhe todos os estados e tamanhos de tela (celular, tablet, desktop), incluindo textos longos, listas vazias, erros de validação e estados de foco e desabilitado. Verifique contraste, tamanho de alvos de toque e navegação por teclado desde o desenho.
4. Faça a revisão de design com critérios claros (clareza, consistência com o sistema, acessibilidade, viabilidade técnica) e registre as decisões e os motivos.
5. Prepare a entrega: componentes nomeados como no código, variáveis de design (cores, espaçamentos e tipografia) em vez de valores soltos, comportamento e animações descritos, regras de responsividade, textos finais e recursos exportados. Marque o que está pronto para implementar.
6. Acompanhe a implementação com a engenharia: revise a primeira versão contra o design em dispositivos reais, aceite desvios justificados e registre as diferenças. Atualize o design quando a implementação revelar um problema.

## Entrega

Entregue o fluxo e os estados, os protótipos com o resultado dos testes, o design final com variáveis e componentes nomeados, as especificações de comportamento e responsividade, os recursos exportados e o registro de decisões e de desvios aceitos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma nova tela de checkout, desenhe o fluxo e todos os estados, teste um protótipo clicável com cinco pessoas, corrija o campo de endereço que confundiu quatro delas, entregue com componentes do sistema de design e revise a implementação em um celular real.

## Skills relacionadas

- [frontend-design](../frontend-design/SKILL.md) para a identidade visual e a implementação da interface.
- [design-system-and-component-library](../design-system-and-component-library/SKILL.md) para os componentes e variáveis usados no design.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) para testar o protótipo com pessoas reais.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
