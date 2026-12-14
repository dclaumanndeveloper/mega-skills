---
name: outbound-webhook-architecture
description: "Use when a service publishes events to subscriber-managed HTTP endpoints and needs subscription lifecycle, signing, and per-recipient delivery tracking. Use ao projetar ou revisar webhooks de saída."
---

# Arquitetura de webhooks de saída

## Parte 1 — Leitura e diagnóstico

1. Identifique os eventos publicáveis, os responsáveis, os destinos permitidos por organização e os dados mínimos do payload. Defina a versão do contrato, a identidade do evento, a garantia de entrega e o escopo de ordenação. Diferencie confirmação HTTP de processamento de negócio pelo assinante.
2. Modele cadastro, verificação, ativação, alteração, suspensão e revogação da assinatura. Defina quem está autorizado a mudar o destino, reenviar eventos e rotacionar as chaves. Documente se eventos pendentes são cancelados ou reaprovados ao mudar o endpoint.
3. Defina políticas de expiração, retenção, tentativas e acompanhamento por destinatário. Planeje limites para evitar que um destino indisponível consuma a capacidade dos demais. Em modo somente leitura, entregue os contratos, a matriz de resultados e o plano de teste.

## Parte 2 — Implementação e validação

1. Persista a intenção de entrega e vincule cada trabalho à identidade do evento, à assinatura e à revisão do destino. Use um identificador estável de entrega e um identificador distinto por tentativa. Reutilize `transactional-outbox` quando a publicação precisar acompanhar uma gravação de negócio.
2. Verifique controle do endpoint antes de ativar e revalide a associação, o escopo e o estado vigente no despacho, inclusive para trabalhos já reservados. Restrinja conexões de saída a destinos HTTPS autorizados. Impeça acesso a redes internas e serviços de infraestrutura usando controles de saída e validação no ponto de conexão. Bloqueie redirecionamentos por padrão. Uma alteração de destino exige validação e tratamento explícito das entregas antigas.
3. Assine os bytes efetivamente transmitidos conforme o contrato, com identificação da chave e timestamp. Isole segredos por assinatura e mantenha-os fora de logs. Planeje uma janela de verificação para rotação de chave quando houver coexistência autorizada. Ao revogar a assinatura, impeça novos envios e registre tentativas que já estavam em trânsito.
4. Registre resultado, atraso e falha por entrega. Trate timeout como resultado incerto e mantenha a identidade da entrega na retentativa para que o assinante possa deduplicar. Adote retentativas limitadas conforme o contrato, com espera progressiva e variação aleatória. Para reenvio autorizado, verifique novamente o escopo, o destino e a retenção.
5. Teste com destinos controlados. Simule timeout após o recebimento, endpoint alterado, chave rotacionada, revogação com trabalho já reservado e um assinante lento enquanto os demais recebem normalmente. Verifique assinatura, identificadores, ausência de segredos nos registros e estado final por destinatário.

Entregue o contrato de assinatura e entrega, a tabela de tentativas e estados, os controles de cadastro e revogação e os resultados dos testes. Use `transactional-inbox` quando o escopo incluir o receptor.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para enviar eventos a endpoints de clientes, assine cada entrega, registre o resultado por destinatário, reenvie com espera progressiva e desative endpoints que falham por muito tempo, avisando o dono.

## Skills relacionadas

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) para consumir webhooks em fluxos de automação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
