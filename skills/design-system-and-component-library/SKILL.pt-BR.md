---
name: design-system-and-component-library
description: "Use when building a design system, consolidating existing interfaces, or maintaining a shared component library. Use ao criar ou consolidar um design system com tokens, componentes acessíveis e testes de regressão visual."
---

# Design system e biblioteca de componentes

## Parte 1 — Leitura e planejamento

1. Leia a stack, a estrutura dos pacotes, as convenções de estilo e a identidade visual disponível. Em projetos novos, use as primeiras jornadas para definir os componentes prioritários. Em interfaces existentes, inventarie componentes, estilos, variantes, estados e consumidores, com exemplos das diferenças que precisam ser preservadas.
2. Para temas (como o modo escuro), separe tokens básicos de tokens semânticos e troque apenas o mapeamento entre eles por tema, respeitando a preferência do sistema com uma escolha explícita do usuário, verificando o contraste em cada tema e evitando cores fixas nos componentes. Defina a origem dos tokens e organize valores básicos e nomes semânticos para cor, tipografia, espaçamento e outros atributos em uso. Mapeie temas e contrastes, com critérios de acessibilidade e responsividade.
3. Para cada componente prioritário, documente estados, variantes, comportamento por teclado, gerenciamento de foco e contratos públicos. Planeje a migração por fluxo, com critérios para compatibilidade, descontinuação e reversão.
4. Entregue o inventário, as decisões, a ordem de adoção e os critérios de aceite. Para pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Implemente os tokens no formato da stack e conecte os componentes a nomes semânticos. Reutilize primitivas existentes quando cobrirem o comportamento necessário. Se houver temas, valide contraste e legibilidade nos estados de cada tema suportado.
2. Implemente componentes com semântica HTML, estilos de foco, suporte a teclado e estados definidos no planejamento. Documente a API, variantes, composição e exemplos no catálogo existente ou em um catálogo como Storybook quando couber.
3. Em um design system novo, valide os componentes em uma jornada real antes de ampliar a biblioteca. Na consolidação, migre por fluxo, preserve contratos consumidos e use descontinuação ou compatibilidade temporária onde houver dependências ativas.
4. Execute testes de interação usando os pontos de entrada reais dos componentes. Cubra foco, teclado, estados de erro e desabilitado, responsividade, temas e conteúdo longo. Configure regressão visual com fontes, viewport e dados previsíveis. Revise as diferenças antes de aceitar novas referências.
5. Entregue os componentes e tokens, exemplos de adoção, resultados dos testes e instruções de migração. Se a biblioteca for distribuída, registre a política de versionamento e as mudanças incompatíveis.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao consolidar três botões diferentes de um produto, defina tokens semânticos de cor e espaçamento, crie um único componente com estados de foco, desabilitado e carregando, migre uma tela por vez e cubra o teclado e a regressão visual antes de remover os botões antigos.

## Skills relacionadas

- [frontend-design](../frontend-design/SKILL.md) para decisões de identidade visual e composição.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para auditar comportamento acessível.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para integrar verificações ao CI.
- [microfrontend-architecture](../microfrontend-architecture/SKILL.md) para dividir interfaces em microfrontends.
- [ui-prototyping-and-design-handoff](../ui-prototyping-and-design-handoff/SKILL.md) para entregar designs com componentes e variáveis do sistema.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
