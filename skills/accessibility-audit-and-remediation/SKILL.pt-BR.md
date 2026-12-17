---
name: accessibility-audit-and-remediation
description: Use when auditing web accessibility against WCAG 2.2 AA, fixing accessibility barriers, or adding accessibility regression tests. Use também para auditoria e correção de acessibilidade WCAG, navegação por teclado e testes de regressão.
---

# Auditoria e correção de acessibilidade digital

Use WCAG 2.2 níveis A e AA como referência, salvo quando o projeto definir outro padrão. Audite jornadas reais, priorize barreiras e corrija os problemas no escopo solicitado.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

Para auditar e corrigir textos alternativos em lote por contexto de uso, use [image-alt-text-audit-and-generation](../image-alt-text-audit-and-generation/SKILL.md).

## 1. Definir o escopo

- Confirme revisão, rotas, componentes compartilhados, tarefas críticas e estados como carregamento, erro e confirmação. Identifique navegadores, tamanhos de tela e tecnologias assistivas disponíveis. Use dados de teste em jornadas autenticadas.
- Registre as combinações testadas e as limitações. Teste as etapas de ponta a ponta quando uma barreira puder impedir a conclusão da tarefa.

## 2. Auditar e relatar

- Reutilize a suíte do projeto ou uma ferramenta como axe-core para detectar problemas verificáveis automaticamente. Complemente com testes manuais. Registre verificações indisponíveis, como teste em leitor de tela sem acesso à ferramenta. Um scan limpo cobre apenas as regras executadas.
- Percorra a interface por teclado. Confira ordem e visibilidade do foco, foco encoberto, diálogos, retorno do foco e formas de sair dos componentes. Verifique nomes, papéis, estados, rótulos, mensagens de erro e anúncios dinâmicos com leitor de tela quando disponível.
- Confira contraste, informação transmitida por cor, ampliação e reflow, alternativas textuais, alvos de interação e alternativas a arrastar quando aplicáveis. Em formulários, verifique instruções, erros e correção de entradas ao longo da jornada.
- Para cada achado, registre rota e estado, critério WCAG, passos, resultado esperado e observado, impacto, evidência e correção proposta. Priorize pela tarefa afetada, gravidade e frequência.

## 3. Corrigir e evitar regressões

- Corrija na origem, priorizando componentes compartilhados e controles HTML nativos. Use ARIA quando necessário para comunicar semântica ou estado. Preserve os fluxos, os dados e os contratos existentes.
- Reexecute a jornada e os testes manuais pertinentes após a correção. Adicione testes direcionados para comportamentos observáveis, como navegação por teclado, retorno do foco, nomes acessíveis e mensagens de erro. Reutilize [automated-regression-testing](../automated-regression-testing/SKILL.md) para integrar os checks quando solicitado.
- Quando for exigido, publique uma declaração de acessibilidade com o padrão e a versão adotados, o escopo avaliado, o método, o nível de conformidade por critério, as limitações conhecidas, a data da avaliação e um canal para relatar barreiras, e atualize-a a cada nova avaliação. Registre critérios aprovados, reprovados, inaplicáveis e não verificados no escopo. Restrinja qualquer conclusão de conformidade às páginas, processos e critérios efetivamente avaliados.

## Entregar

Inclua relatório priorizado, alterações implementadas, testes executados, evidências e pendências. Reporte os achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e, para cada correção, indique a verificação usada. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um checkout, envie o formulário com um erro usando apenas teclado. Verifique se o usuário consegue localizar e corrigir o campo, se a mensagem está associada a ele e se o leitor de tela anuncia a informação quando aplicável. Corrija o componente e teste também a confirmação do pedido.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## Skills relacionadas

- [mobile-accessibility](../mobile-accessibility/SKILL.md) para auditar acessibilidade em apps móveis.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) para incluir usuários de tecnologia assistiva em testes de usabilidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
