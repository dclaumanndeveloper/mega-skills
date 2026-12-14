---
name: authentication-and-session-management
description: "Use when auditing or implementing application login, account linking and unlinking, account recovery, SSO, MFA, passwordless login with WebAuthn/FIDO2 passkeys, or session lifecycle controls. Use ao diagnosticar ou implementar autenticação sem senha com passkeys, chaves de segurança FIDO2, vinculação e desvinculação de contas e gestão de sessões."
---

# Autenticação e gestão de sessões

## Parte 1 — Leitura e diagnóstico

Mapeie como cada provedor externo identifica o titular e como a aplicação vincula, desvincula e recupera contas. Verifique colisões de e-mail, vínculos existentes e contas sem outra forma de entrada.

Para login sem senha, mapeie o identificador da parte confiável (RP ID), origens HTTPS permitidas por ambiente, navegadores, passkeys sincronizadas e chaves físicas FIDO2 vinculadas ao dispositivo. Defina requisitos de verificação do usuário e recuperação antes do cadastro.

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

### Vinculação e desvinculação de contas

- Exija reautenticação recente na conta local e confirmação explícita. Vincule a transação à sessão, ao provedor e à ação. Para OpenID Connect, valide a resposta com a biblioteca do provedor, incluindo state, nonce, emissor e audiência. Comprove o controle da identidade externa antes de associá-la.
- Garanta unicidade do par emissor e sujeito (iss, sub) no domínio de identidade com restrição transacional. Nunca una contas apenas pelo e-mail. Se a identidade já estiver vinculada a outra conta, preserve ambas e encaminhe para recuperação verificada sem revelar o outro titular.
- Antes de desvincular, comprove outra forma de entrada permitida pela política e proteja a última credencial contra remoções simultâneas. Revogue os tokens da integração, encerre as sessões dependentes, notifique o titular e registre a ação sem segredos.
- Teste com provedores simulados o vínculo válido, e-mails iguais com sujeitos diferentes, disputa pela mesma identidade, remoção do último método e recuperação pelo método restante.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Autenticação sem senha com passkeys

- **Cadastro.** Use uma biblioteca WebAuthn mantida. Vincule o cadastro à criação verificada da conta ou à reautenticação recente. Use um identificador de usuário estável e opaco e solicite credenciais detectáveis para login sem digitar o nome de usuário. Armazene o ID único da credencial por RP, a chave pública, o vínculo com a conta e os metadados necessários à biblioteca. Mantenha chaves privadas e biometria no autenticador.
- **Verificação.** No cadastro e no login, gere no servidor um desafio aleatório novo, vincule-o à sessão e à finalidade, defina expiração curta e consuma-o atomicamente em caso de sucesso. Valide tipo de operação, desafio, origem exata permitida, hash do RP ID, presença do usuário e verificação de identidade exigida. No login, valide a assinatura com a chave registrada, confira a titularidade e o identificador de usuário retornado quando presente e renove o identificador da sessão após a validação.
- **Ciclo de vida.** Permita várias credenciais, nomes e revogação individual. Exija nova verificação para alterações, avise o titular e garanta uma forma de recuperação antes de remover o último fator. Preserve o nível de segurança exigido pela conta durante a recuperação e revise sessões existentes após perda do dispositivo. Trate cancelamento e indisponibilidade do autenticador sem reduzir silenciosamente a proteção.
- **Validação.** Use contas de teste isoladas e autenticadores virtuais para cadastro, login sem senha, desafios expirados ou reutilizados, origem incorreta, conta divergente e credenciais revogadas. Confirme que apenas um envio concorrente do mesmo desafio tem sucesso. Teste perda de dispositivo com uma segunda credencial e registre os navegadores, plataformas e chaves físicas verificados.

### Exemplo

Se a recuperação de senha envia um link que não expira, defina um prazo curto e uso único, invalide as sessões ao trocar a senha e teste o link expirado, reutilizado e de outra conta.

## Skills relacionadas

- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) para credenciais de integração e rotação.
- [cybersecurity-review](../cybersecurity-review/SKILL.md) para revisão de segurança do projeto.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
