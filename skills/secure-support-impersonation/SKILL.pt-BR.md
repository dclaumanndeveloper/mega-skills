---
name: secure-support-impersonation
description: "Use when reviewing or implementing support impersonation, temporary access for support agents to view a customer account as the user. Use ao revisar ou implementar acesso temporário de suporte à conta do cliente para reproduzir problemas como o usuário."
---

# Acesso seguro de suporte a contas de clientes

## Parte 1 — Leitura e diagnóstico

1. Reúna a política de atendimento, um chamado anonimizado, as rotas administrativas e os registros disponíveis. Verifique se dados sintéticos ou uma tela de diagnóstico mascarada resolvem o problema sem abrir a conta.
2. Mapeie quem solicita, aprova, consente e revoga o acesso. Para cada chamado, identifique operador, cliente, organização, recursos necessários, finalidade e prazo. Registre lacunas de consentimento e de separação de funções.
3. Siga uma ação da interface até a API, filas e trilha de auditoria. Confira se o operador continua identificável e se o servidor restringe a sessão mesmo quando o cliente tem privilégios administrativos.

Em **modo somente leitura**, entregue o fluxo e a matriz de ações permitidas e negadas. Registre cada achado em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem abrir sessões reais ou alterar o projeto.

Em revisão ou auditoria completa, entregue e confira os relatórios `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Informe falhas de geração.

## Parte 2 — Implementação e testes

1. Exija MFA recente do operador, chamado ativo, aprovação independente e consentimento registrado do cliente para o escopo e prazo. Negue solicitações incompletas. Nunca peça a senha ou reutilize a sessão do cliente.
2. Crie uma concessão temporária no servidor vinculada ao operador, conta, organização e chamado. Isole a sessão de suporte da sessão normal. A cada ação, valide a concessão e limite o acesso à interseção das permissões do cliente, da função de suporte e do escopo aprovado.
3. Permita por padrão apenas leituras explicitamente autorizadas e mascare dados sensíveis. Bloqueie pagamentos, reembolsos, exportações, alterações de credenciais e permissões e novas delegações. Aplique as regras na API e nos processos assíncronos.
4. Exiba uma faixa persistente com a conta assistida, organização, tempo restante e botão de saída. Notifique o cliente no início e no fim e permita que ele revogue o acesso imediatamente.
5. Registre solicitação, aprovação, início, ações aceitas e negadas e encerramento com operador real, conta alvo, organização, chamado, horário e resultado. Exclua segredos e conteúdo privado. Negue o acesso se a auditoria obrigatória não puder ser gravada.
6. Invalide a concessão ao expirar, fechar o chamado, perder permissão ou retirar consentimento. Encerre conexões ativas, limpe dados locais da sessão e revalide tarefas pendentes antes de executá-las.
7. Automatize testes com duas organizações fictícias. Cubra aprovação ausente, leitura permitida, troca de organização, escrita negada pela API, expiração e revogação com duas abas abertas. Verifique a autoria nos registros e a continuidade da sessão normal do cliente.

Entregue as mudanças, resultados dos testes, limites conhecidos e procedimento para desativar o recurso e invalidar concessões ativas.

### Exemplo

Para reproduzir uma falha na tela de pedidos, permita ao suporte consultar o pedido autorizado com dados mascarados. Confirme que um reembolso é negado e que atualizar a tela após revogação não retorna dados.

## Skills relacionadas

- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para políticas entre organizações.
- [security-audit-logging](../security-audit-logging/SKILL.md) para integridade e retenção dos eventos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
