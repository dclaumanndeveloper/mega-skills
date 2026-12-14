---
name: skill-catalog-validation-and-maintenance
description: "Use when validating or maintaining an Agent Skills repository, its documentation, or installation workflow. Use ao conferir SKILL.md, catálogo, contagens, links e instalação de skills."
---

# Validação e manutenção do catálogo de skills

## Parte 1 — Leitura e diagnóstico

1. Identifique a branch de referência, a estrutura das skills, o formato do catálogo e os agentes que o projeto declara suportar. Leia o README, os comandos de instalação e as regras de contribuição existentes.
2. Compare os caminhos dos arquivos SKILL.md com as entradas do catálogo. Identifique skills ausentes, entradas órfãs, caminhos repetidos e divergências entre os subtotais, a soma e o total de arquivos.
3. Valide o cabeçalho YAML e confira se o campo name corresponde à pasta, a descrição indica quando aplicar a skill e os links relativos apontam para arquivos existentes. Considere que uma instalação parcial pode não incluir as skills relacionadas.
4. Antes de aprovar uma skill nova, procure candidatas por termos e sinônimos em todas as categorias e compare os `SKILL.md` por gatilhos, objetivos, fluxo e entregáveis. Se houver duplicação ou sobreposição funcional, encaminhe a ampliação ou consolidação de uma skill existente. Para uma nova skill, verifique se a entrega registra as candidatas comparadas e a lacuna de escopo.
5. Para mudanças de conteúdo, use exemplos de pedidos dentro e fora do escopo. Registre quais verificações podem rodar automaticamente e quais exigem uma sessão real no agente. Em pedidos de auditoria, entregue apenas diagnóstico, evidências e correções propostas.

## Parte 2 — Implementação e testes

1. Corrija a entrada do catálogo junto com a mudança da skill. Recalcule subtotais a partir das seções e cruze o total com o inventário real. Trate divergências de caminho mesmo quando os números coincidirem.
2. Quando a tarefa incluir automação, reutilize o CI e as ferramentas existentes. Valide YAML com um parser, confira a correspondência entre arquivos e catálogo e faça a verificação apontar o arquivo, a seção ou a referência incorreta. Separe falhas locais determinísticas de indisponibilidade de links externos.
3. Teste a instalação em um diretório isolado com o comando documentado e confira os arquivos instalados. Para agentes disponíveis, teste pedidos representativos e registre o resultado observado. Quando só for possível verificar a instalação, reporte a execução no agente como pendente.
4. Se a skill usar material externo, escreva o fluxo em linguagem própria, registre a referência e verifique a licença antes de reutilizar conteúdo ou código. Preserve as atribuições exigidas.
5. Após uma publicação autorizada, confirme a branch, releia o README e compare novamente o inventário remoto com o catálogo. Entregue as alterações, as contagens, as verificações executadas e o que ficou pendente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de aceitar um PR que adiciona uma skill, confira que a pasta e o `name` coincidem, que a descrição diz quando usar, que os links relativos existem, que a linha do catálogo e as contagens batem com os arquivos e que a skill não duplica o escopo de outra já existente.

## Referência e skills relacionadas

- [Anthropic Skills — skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) para desenho, avaliação e refinamento de skills. O fluxo deste catálogo acrescenta conferência de inventário, subtotais e instalação.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para integrar verificações ao CI.
