---
name: authorization-and-tenant-isolation
description: "Use when auditing or implementing role-based and attribute-based authorization, organization invitations and tenant isolation. Use ao revisar ou implementar RBAC, ABAC, convites para organizações e isolamento entre organizações."
---

# Autorização e isolamento entre organizações

## Parte 1 — Leitura e diagnóstico

Para convites, identifique quem pode convidar, quais papéis pode delegar e como o destinatário comprova sua identidade. Acompanhe emissão, reenvio, aceite, expiração e revogação até a criação do vínculo.

1. Leia os pontos de entrada, os modelos de identidade, vínculos e papéis, e as políticas existentes. Inclua APIs, tarefas assíncronas, exportações, arquivos, índices de busca e cache. Identifique a origem confiável da identidade e da organização ativa.
2. Monte uma matriz de sujeito, ação, recurso e organização. Use RBAC para permissões por papel e ABAC para condições de contexto, como vínculo ativo, propriedade e estado do recurso. Registre regras de precedência, compartilhamento explícito, contas de serviço e operações administrativas.
3. Localize onde cada decisão é aplicada e como mudanças de vínculo e papel são propagadas. Entregue a matriz, as lacunas com evidências e critérios de aceite. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize a camada de autorização da stack. Valide o vínculo com a organização e aplique a política no servidor. Derive identidade e atributos de fontes confiáveis e trate identificadores recebidos como seletores de recursos sujeitos à autorização. Adote negação por padrão para ações sem regra aplicável.
2. Aplique o escopo da organização em leituras e escritas, inclusive agregações e operações em lote. Preserve o escopo em cache, filas, busca e armazenamento. Se houver políticas por linha no banco, verifique a identidade usada pela aplicação, a configuração do pool e os papéis que podem contornar essa proteção.
3. Verifique autorização ao agendar e executar tarefas que operam em nome de usuários, conforme a política definida. Para arquivos privados, autorize a emissão de links e limite sua validade. Defina prazo de propagação da revogação e invalide permissões em cache segundo esse prazo.
4. Teste a matriz em ambiente isolado com organizações e contas fictícias. Cubra acessos permitidos e negados, alterações de papel, revogação, operações em lote e separação de resultados de cache, busca e exportação. Inclua testes dos fluxos administrativos autorizados.
5. Entregue as alterações, os resultados de testes e as políticas adotadas. Documente exceções, prazo de revogação e o plano de migração para vínculos existentes.

### Convites para organizações

- Autorize o remetente no servidor. Vincule cada convite à organização, ao destinatário, ao papel permitido e ao prazo. Gere um token aleatório de alta entropia, guarde apenas o hash e invalide a versão anterior ao reenviar. Não registre o token em logs.
- A abertura do link apenas exibe a confirmação. Exija aceite explícito em sessão autenticada com proteção contra CSRF e identidade verificada correspondente ao destinatário. Revalide a permissão do remetente, o papel e a política atual da organização.
- Em uma transação, consuma o convite apenas se vigente, pendente e não revogado e crie o vínculo uma única vez. Preserve o papel de membros existentes. Registre emissão, aceite, recusa e revogação com ator, organização e resultado.
- Teste aceite válido, destinatário divergente, outra organização, reenvio, expiração, perda de permissão e revogação. Dois aceites simultâneos devem gerar no máximo um vínculo, sem elevação de privilégio.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma API em que o identificador do pedido vem na URL, verifique a organização do usuário no servidor para cada acesso e teste que um usuário de outra organização recebe negação ao pedir o mesmo identificador.

## Skills relacionadas

- [dual-control-and-approval-workflows](../dual-control-and-approval-workflows/SKILL.md) para alçadas e segregação de funções em operações de negócio.
- [secure-support-impersonation](../secure-support-impersonation/SKILL.md) para sessões de suporte em contas de clientes.
- [authentication-and-session-management](../authentication-and-session-management/SKILL.md) para identidade, login e sessões.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) para recursos e limites por plano.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
