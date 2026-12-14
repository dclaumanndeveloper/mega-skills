---
name: api-composition-and-bff
description: "Use when web or mobile needs a Backend for Frontend or request-time API composition from several services. Use quando uma jornada exige composição de APIs por canal e respostas parciais sob falha."
---

# Composição de APIs por canal

## Parte 1 — Leitura e diagnóstico

1. Escolha uma jornada e mapeie as chamadas atuais por canal, quem fornece cada campo e quais dependências podem rodar em paralelo. Identifique chamadas repetidas, cadeias sequenciais e diferenças entre web e mobile. Meça latência, volume e taxa de erros no fluxo de referência.
2. Defina o contrato de resposta. Classifique os campos como obrigatórios, opcionais ou condicionados à autorização. Documente como distinguir dado ausente, indisponível, desatualizado ou sem permissão, evitando revelar a existência de recursos protegidos. Combine com o cliente como cada estado será exibido.
3. Defina o orçamento de tempo de ponta a ponta e os limites por dependência. Registre o comportamento em falha e quando usar cache autorizado. Delimite o que pertence à adaptação por canal e o que permanece nos serviços de domínio. Use `read-models-and-projections` se a jornada exigir uma visão materializada. Em modo somente leitura, entregue diagnóstico e proposta.

## Parte 2 — Implementação e validação

1. Implemente o BFF ou o endpoint de composição usando os clientes existentes. Consulte apenas os dados necessários. Execute chamadas independentes com concorrência limitada e propague o prazo restante e o cancelamento. Quando houver repetição de chamadas, restrinja-a às operações seguras dentro do orçamento. Para limites globais de sobrecarga, use `rate-limiting-and-backpressure`.
2. Preserve identidade e escopo com mecanismos confiáveis da aplicação. Propague credenciais com escopo mínimo e mantenha a autorização do recurso no serviço responsável. Se usar cache privado, inclua conta, organização e contexto de permissão na chave e valide o acesso na reutilização. Separe os dados privados do cache compartilhado.
3. Para uma dependência opcional, devolva a parte disponível e sinalize a ausência conforme o contrato. Quando falhar uma dependência obrigatória, retorne o erro definido para a jornada. Por exemplo, a página de produto pode abrir sem recomendações, mas um checkout exige preço válido. Evite usar valores vazios ou desatualizados de forma que pareçam respostas válidas.
4. Teste o caminho real em web e mobile quando aplicáveis. Cubra resposta completa, timeout opcional, falha obrigatória, cancelamento, acesso entre contas e alteração de permissões durante a validade do cache. Verifique quantidade de chamadas, latência de cauda, sucesso parcial e carga no serviço de origem. Use `api-contract-compatibility` para validar clientes existentes.

Entregue o mapa de chamadas, o contrato por canal, a matriz de falhas, a implementação ou proposta e os resultados comparados com a referência.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para a tela inicial do aplicativo, que hoje faz cinco chamadas em sequência, crie um BFF que chama perfil, pedidos e recomendações em paralelo com orçamento de 800 ms, devolve a tela sem as recomendações se esse serviço falhar e marca o campo como indisponível em vez de omiti-lo.
