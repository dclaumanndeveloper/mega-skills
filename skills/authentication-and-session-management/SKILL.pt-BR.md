---
name: authentication-and-session-management
description: "Use when auditing or implementing application login, account recovery, SSO, MFA, passkeys, or session lifecycle controls. Use ao diagnosticar ou implementar autenticação e gestão de sessões."
---

# Autenticação e gestão de sessões

## Parte 1 — Leitura e diagnóstico

1. Leia os pontos de entrada, provedores de identidade, middlewares e armazenamento de sessões. Mapeie login, registro, vinculação de contas, MFA, recuperação, renovação e logout por tipo de cliente e privilégio.
2. Identifique quais controles valem para usuários comuns, administradores e contas de emergência. Confira expiração por inatividade e duração máxima, revogação, armazenamento de tokens e comportamento em troca de senha, perda de fator ou desativação de conta.
3. Verifique o comportamento existente a partir de código, configurações e testes. Registre achados com evidência, aplicabilidade, prioridade e critério de aceite. Em pedidos de auditoria, entregue o relatório e encerre nesta etapa.

Em **modo somente leitura**, entregue fluxos de login, MFA, recuperação e sessões revisados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

1. Reutilize provedores e bibliotecas mantidas. Para SSO via OIDC, use Authorization Code com PKCE conforme o cliente e valide emissor, audiência, expiração, assinatura e os parâmetros de correlação aplicáveis. Restrinja URLs de retorno às registradas e vincule contas pela identidade estável do provedor. Exija reautenticação para vinculações sensíveis.
2. Proteja contas privilegiadas com MFA resistente a phishing quando disponível. Para passkeys, use uma biblioteca WebAuthn e valide desafio de uso único, origem e RP ID. Planeje cadastro, remoção e recuperação de fatores, com verificação adicional para mudanças sensíveis.
3. Em aplicações web com cookies de sessão, use Secure, HttpOnly e SameSite compatível com o fluxo, com proteção contra CSRF nas operações que alteram estado. Renove o identificador após login ou elevação de privilégio. Aplique prazos no servidor e implemente logout e revogação compatíveis com o modelo de sessão e o provedor.
4. Se houver renovação por tokens, use o mecanismo de rotação do provedor e documente o intervalo até a revogação efetiva. Proteja recuperação com verificadores de uso único e validade curta, respostas que preservem a privacidade da conta e limites de tentativas. Registre eventos relevantes sem guardar credenciais, códigos ou tokens.
5. Teste em ambiente isolado login, MFA ou passkeys, recuperação, expiração, renovação, logout e revogação. Verifique que sessões expiradas ou revogadas perdem acesso dentro do prazo definido e que indisponibilidade do provedor não concede acesso. Valide clientes existentes e um plano de migração quando o fluxo estiver em produção.
6. Entregue as alterações, os controles por tipo de conta, as evidências dos testes e as limitações do provedor. Documente como revogar sessões e recuperar acesso administrativo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a recuperação de senha envia um link que não expira, defina um prazo curto e uso único, invalide as sessões ao trocar a senha e teste o link expirado, reutilizado e de outra conta.

## Skills relacionadas

- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) para credenciais de integração e rotação.
- [cybersecurity-review](../cybersecurity-review/SKILL.md) para revisão de segurança do projeto.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
