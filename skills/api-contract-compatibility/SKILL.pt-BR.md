---
name: api-contract-compatibility
description: Use when reviewing HTTP APIs, RabbitMQ events, or gRPC contracts for breaking changes, planning compatible migrations, or configuring contract checks in CI. Use também para revisar compatibilidade de contratos de API HTTP, eventos RabbitMQ ou gRPC, checagens no CI e a descontinuação e desativação de versões antigas.
---

# Contratos e compatibilidade de APIs e eventos

Compare o candidato com os contratos publicados que ainda têm consumidores. Avalie se versões antigas e novas podem coexistir durante a implantação.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar contratos e versões

- Localize OpenAPI, schemas de eventos, arquivos Protobuf, clientes gerados, testes de contrato e configurações de CI. Use a revisão ou o artefato efetivamente publicado como referência e registre seu identificador. Quando a referência estiver indisponível, marque a verificação como pendente.
- Identifique consumidores, versões suportadas, dependências e ordem de atualização. Para eventos, considere mensagens em trânsito, reentregas e reprocessamento de mensagens antigas. Verifique a compatibilidade nos sentidos em que versões distintas podem coexistir.

## 2. Comparar e testar

| Contrato | O que verificar |
| --- | --- |
| HTTP | Rotas, métodos, parâmetros, autenticação, tipos, campos obrigatórios, códigos de resposta e comportamento observado por clientes. Avalie requests e responses separadamente. |
| RabbitMQ | Exchange, routing key, bindings, tipo de evento, envelope, schema e significado dos campos. Verifique produtor antigo com consumidor novo e a combinação inversa quando estiverem no plano de implantação. |
| gRPC | Serviços, métodos, streaming, mensagens, números e tipos de campos. Reserve nomes e números removidos quando aplicável e verifique compatibilidade binária, JSON e clientes gerados conforme o uso. |

- Use comparadores adequados ao formato, como oasdiff para OpenAPI e Buf para Protobuf, conforme a stack. Para eventos, use o verificador compatível com o formato e o registro de schemas adotado. Compare também exemplos e comportamento com testes de contrato quando uma mudança semântica puder escapar ao comparador.
- Para cada incompatibilidade, cite o contrato, o elemento alterado, a direção afetada, os consumidores conhecidos e a evidência. Registre limitações quando existirem consumidores ou dados sem cobertura.

## 3. Planejar migração e integrar ao CI

- Prefira mudanças aditivas quando forem compatíveis com os clientes suportados. Para mudanças incompatíveis, proponha versionamento ou coexistência, com ordem de atualização, verificação de adoção e critério de desativação. Preserve a possibilidade de reprocessar mensagens dentro da retenção definida.
- Para descontinuar uma versão ou um campo, siga um ciclo explícito: anuncie com data de desligamento e caminho de migração, sinalize a descontinuação na própria resposta (por exemplo, cabeçalhos `Deprecation` e `Sunset` ou campos marcados como descontinuados na documentação), meça o uso por consumidor, avise os que ainda usam, estenda o prazo só com justificativa e desative primeiro de forma reversível (por exemplo, erro controlado em janela) antes da remoção definitiva. Só remova após o uso chegar a zero ou a exceção ser aprovada.
- Use no CI uma referência publicada identificável, versões fixas das ferramentas e um check com nome estável. Quando a política exigir bloqueio, falhe em caso de incompatibilidade sem exceção autorizada ou verificação obrigatória indisponível. Registre exceções com responsável, escopo, justificativa e prazo.
- Teste um caso que passa e outro que deve bloquear. Vincule o resultado à [revisão de release](../release-readiness-review/SKILL.md) quando fizer parte do processo. Informe se o check foi executado e se o bloqueio foi efetivamente verificado no projeto.

## Entregar

Apresente referências comparadas, resultado por contrato, estratégia de migração e estado do CI, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Use [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) para aplicar mudanças de topologia ou mensageria. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um produtor passar a exigir um campo novo no schema de um evento, teste o consumidor novo com uma mensagem antiga. Se houver falha, planeje uma etapa em que o consumidor aceite as duas versões antes de tornar o campo obrigatório.

## Skills relacionadas

- [rest-api-design](../rest-api-design/SKILL.md) para o desenho das rotas, erros e paginação antes de versionar.
- [integration-test-dependencies](../integration-test-dependencies/SKILL.md) para testes de contrato do consumidor e dublês de teste.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
