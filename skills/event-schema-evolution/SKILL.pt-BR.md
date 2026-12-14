---
name: event-schema-evolution
description: "Use when reviewing, planning, implementing, or testing a change to a published event or CDC schema across producer and consumer versions. Use também para revisar, planejar, implementar e testar mudanças em esquemas de eventos publicados ou CDC entre versões de produtores e consumidores."
---

# Evolução de esquemas de eventos e dados

Use a etapa de leitura para revisar contratos e entregar um plano. Use a implementação quando o pedido incluir alterações no projeto. Reutilize [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para a comparação de contratos.

## Parte 1 — Leitura, revisão e planejamento

- Trabalhe em modo de leitura. Identifique schemas efetivamente publicados, formato, versão, política do registro, produtores, consumidores, tópicos ou filas e janela de retenção. Inclua CDC, mensagens em trânsito, DLQ, reprocessamento e consumidores externos conhecidos. Registre a origem de cada evidência e as dependências ainda desconhecidas.
- Compare o candidato com as versões que coexistirão ou que ainda podem ser reprocessadas. No sentido backward, verifique se o consumidor novo lê eventos antigos. No sentido forward, verifique se consumidores antigos leem eventos novos. Quando a política for transitiva, confira todas as versões exigidas. Use o comparador do formato e valide semântica, defaults, precisão, enums e chaves com exemplos.
- Classifique as mudanças. Para as incompatíveis, proponha coexistência de campos, leitores compatíveis, adaptação no consumidor ou uma nova versão de evento. Defina ordem de atualização, métricas de adoção, critérios de retirada e rollback. Entregue matriz produtor × consumidor, evidências, pendências e plano.

Em **modo somente leitura**, entregue contratos de eventos e riscos de compatibilidade no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

- Implemente a transição no código e nos schemas versionados. Preserve os contratos publicados. Atualize schemas, serializadores, leitores e fixtures. Se coexistirem campos, defina fonte de verdade, precedência e tratamento de divergências. Se coexistirem envelopes, preserve a identidade lógica para evitar efeitos duplicados.
- Configure no CI o check de compatibilidade contra a referência publicada e testes com as combinações aplicáveis de produtores e consumidores. Cubra eventos antigos do histórico, campos ausentes, valores de fronteira e rollback durante a coexistência. Teste uma mudança compatível e outra que deva reprovar. Uma referência obrigatória ausente deve sinalizar verificação pendente e impedir a liberação conforme a política.
- Para CDC, confirme o comportamento do conector diante do DDL e a sequência com [change-data-capture](../change-data-capture/SKILL.md). Em ambiente autorizado, verifique publicação, leitura, replay e métricas de adoção. Preserve leitores necessários pelo prazo de retenção ou documente o mecanismo que converte o histórico antes de remover a versão antiga.
- Entregue alterações, matriz de compatibilidade verificada, testes, ordem de implantação e procedimento de reversão. Informe quais etapas foram executadas e quais ainda dependem de acesso ou autorização.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para trocar um identificador numérico por texto, preserve o campo existente durante a transição e introduza um campo de texto compatível com o formato. Teste consumidores novos com eventos antigos e consumidores antigos com eventos novos antes de liberar. Só retire o caminho antigo após confirmar a adoção e o tratamento dos eventos retidos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
