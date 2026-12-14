---
name: secure-remote-access-and-zero-trust
description: "Use when securing how people and devices reach internal systems remotely: VPN or zero-trust access, conditional access, device posture, privileged access, and access logging. Use para proteger como pessoas e dispositivos acessam sistemas internos remotamente: VPN ou acesso zero trust, acesso condicional, postura do dispositivo, acesso privilegiado e registro de acessos."
---

# Acesso remoto seguro e zero trust

Esta skill trata do **acesso de pessoas e dispositivos aos sistemas internos**. Os limites de rede entre ambientes de nuvem ficam em [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md), a identidade e o provisionamento em [enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md), sessões de aplicações em [authentication-and-session-management](../authentication-and-session-management/SKILL.md), o host em [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) e as permissões na nuvem em [cloud-iam-least-privilege](../cloud-iam-least-privilege/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Inventarie quem acessa o quê e de onde: equipe, terceiros e contas de serviço, aplicações e servidores acessados, dispositivos (gerenciados ou pessoais) e os caminhos atuais (VPN, SSH direto, painéis expostos, bastiões).
2. Identifique a exposição: serviços administrativos acessíveis da internet, VPN com acesso à rede inteira, credenciais compartilhadas, contas sem autenticação multifator e acessos que nunca expiram.
3. Compare o modelo atual com o princípio de zero trust: cada acesso é autenticado e autorizado por usuário, dispositivo e contexto, ao recurso específico e não à rede toda, sem confiar em estar dentro do perímetro.
4. Avalie o acesso privilegiado: administradores com contas separadas, elevação sob demanda com prazo e justificativa, gravação ou registro das sessões e procedimento de emergência.
5. Avalie a visibilidade: registro de cada acesso com usuário, dispositivo, origem e recurso, alertas para comportamento anormal e retenção compatível com a investigação.

Em **modo somente leitura**, entregue o inventário e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o ambiente.

## Parte 2 — Implementação e validação

1. Exija autenticação multifator resistente a phishing (chaves de segurança ou passkeys) para o acesso remoto, e desative métodos fracos de recuperação ou de segundo fator.
2. Substitua o acesso amplo por acesso por aplicação: um proxy de acesso ou VPN com segmentos mínimos, políticas por grupo e por recurso, e os serviços administrativos sem exposição direta à internet.
3. Aplique acesso condicional por postura do dispositivo (sistema atualizado, disco criptografado, proteção ativa) e por risco do contexto, com alternativa clara para quem for bloqueado.
4. Implante acesso privilegiado sob demanda, com aprovação e prazo, e remova credenciais permanentes e compartilhadas. Dê acesso a terceiros com conta própria, escopo e data final.
5. Mude por etapas, com um grupo piloto e uma via de acesso de emergência testada antes de fechar os caminhos antigos. Meça o efeito sobre o trabalho para evitar contornos.
6. Valide testando acessos legítimos e indevidos: dispositivo fora da política, conta desativada, terceiro após o prazo, acesso a recurso não autorizado e falha do provedor de identidade.

## Entrega

Entregue o inventário de acessos, o modelo de acesso adotado, as políticas por grupo e recurso, o procedimento de emergência, os resultados dos testes de acesso permitido e negado, o registro e os alertas configurados e as exceções com dono e data de revisão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma equipe que acessa o painel administrativo por uma VPN com acesso total, publique o painel atrás de um proxy de acesso por usuário e dispositivo, exija chave de segurança, dê aos administradores elevação com prazo e teste o bloqueio de um notebook sem criptografia.

## Skills relacionadas

- [enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md) para a identidade e o ciclo de vida das contas.
- [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md) para os limites de rede na nuvem.
- [security-audit-logging](../security-audit-logging/SKILL.md) para registros de acesso e retenção.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
