---
name: post-quantum-microservices
description: Use when extracting microservices from an existing codebase or building new microservices with secure, post-quantum-capable service-to-service communication. Use também para extrair ou criar microserviços com comunicação segura e suporte pós-quântico.
---

# Microserviços com comunicação pós-quântica

Implemente um serviço executável e seus pontos de integração. Use [post-quantum-api-security](../post-quantum-api-security/SKILL.md) para os controles de API, padrões criptográficos e gestão de chaves.

## Definir fronteiras e contratos

- Detecte a stack, infraestrutura e convenções existentes. Delimite cada serviço pela capacidade de negócio e pela propriedade dos dados. Identifique consumidores, dependências, transações, requisitos de latência e consistência.
- Use chamadas síncronas quando o consumidor precisar de uma resposta imediata. Use eventos quando a reação puder ocorrer de forma assíncrona. Defina schemas versionados, identidade, autorização, erros, timeouts e compatibilidade com consumidores.
- Para mensagens persistidas, considere redelivery e ordenação conforme o contrato. Use idempotência no consumidor. Se uma gravação e sua publicação precisarem ser consistentes, use outbox transacional ou mecanismo equivalente.

## Implementar em código novo ou existente

| Origem | Fluxo |
| --- | --- |
| Código novo | Implemente uma capacidade de negócio completa, com configuração, armazenamento sob responsabilidade do serviço, contrato e testes de integração. Reutilize infraestrutura compatível do projeto. |
| Código existente | Mapeie consumidores, acessos ao banco e comportamento atual. Extraia uma capacidade por vez. Preserve contratos com uma camada de compatibilidade quando necessária e transfira tráfego de forma gradual. |

- Quando houver banco compartilhado na transição, identifique a fonte de verdade e o único responsável por gravar cada conjunto de dados. Planeje cópia inicial, sincronização das alterações, validação de paridade e transferência de escrita. Considere os dados gravados após o corte ao definir a reversão.
- Defina timeouts, retries limitados e monitoramento de falhas. Propague identificadores de correlação entre chamadas e eventos. Preserve a confidencialidade de payloads, credenciais e chaves em logs.

## Proteger a comunicação entre serviços

- Inventarie as conexões HTTP ou gRPC, os trechos via proxy ou service mesh e as conexões de produtores, consumidores e réplicas do broker. Para cada trecho, registre as pontas, o ponto de terminação TLS, as versões instaladas e o requisito de proteção.
- Use identidades de serviço, autorização por chamada ou tópico e TLS com validação de certificados. Onde ambas as pontas suportarem um perfil híbrido padronizado com ML-KEM e o ambiente permitir, configure-o e confirme o grupo negociado. Documente a autenticação do par separadamente. Em um mesh, verifique o trecho efetivamente protegido pelos proxies.
- Para eventos persistidos, avalie proteção do conteúdo e das chaves conforme retenção e acesso no broker. Se precisar de proteção ponta a ponta além do TLS, use um protocolo publicado e suportado pelos emissores e consumidores.
- Se um componente não suportar o perfil exigido, registre o trecho e prepare a atualização ou substituição. Quando a política permitir transição, mantenha TLS autenticado e documente a exceção com alcance, telemetria, prazo e critério de encerramento. Para trechos obrigatórios, faça a conexão falhar quando o perfil exigido não for negociado.

## Validar e entregar

- Execute testes de contrato e integração para o caminho síncrono e para entrega repetida quando houver eventos. Na extração, verifique paridade, consistência em falha parcial e viabilidade de corte e reversão. Teste com dependências representativas quando disponíveis.
- Verifique em ambiente de teste o perfil negociado por trecho, comportamento diante de pares incompatíveis, rotação de credenciais e impacto de latência. Registre quais trechos foram medidos e quais dependem da infraestrutura de destino.
- Entregue código, contratos e configuração necessários para executar o serviço. Resuma propriedade dos dados, integrações, cobertura pós-quântica e pendências. Inclua sequência de migração e reversão quando extrair código existente. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao extrair pedidos, mantenha uma fonte de escrita durante a cópia inicial e a sincronização. Verifique a paridade antes de transferir a escrita e encaminhar o tráfego. Use outbox para publicar mudanças e trate entregas repetidas no consumidor. Se o broker não suportar o perfil híbrido, registre a lacuna de produtores e consumidores separadamente e valide a atualização antes de exigir o perfil nesses trechos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
