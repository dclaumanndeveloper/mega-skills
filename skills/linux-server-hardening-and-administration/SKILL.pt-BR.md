---
name: linux-server-hardening-and-administration
description: "Use when securing or operating Linux servers and virtual machines: SSH and access, users and privileges, firewall, services, logs, updates, and baseline verification. Use para proteger e operar servidores Linux e máquinas virtuais: SSH e acesso, usuários e privilégios, firewall, serviços, logs, atualizações e verificação de uma linha de base."
---

# Administração e hardening de servidores Linux

Esta skill cobre o **host Linux** (servidor ou máquina virtual). Contêineres e Kubernetes ficam em [container-runtime-hardening](../container-runtime-hardening/SKILL.md) e [kubernetes-operations](../kubernetes-operations/SKILL.md), a aplicação de atualizações e fim de suporte em [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md), a infraestrutura declarativa em [infrastructure-as-code](../infrastructure-as-code/SKILL.md) e scripts em [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md). Aja somente em servidores autorizados e evite mudanças que possam travar o próprio acesso sem uma saída segura.

## Parte 1 — Leitura e diagnóstico

1. Identifique a distribuição e a versão, o papel do servidor, o ambiente, como é provisionado e quem o acessa. Levante portas abertas e serviços em execução, usuários e grupos, chaves autorizadas, regras de `sudo`, tarefas agendadas e pacotes instalados.
2. Revise o acesso: SSH com autenticação por chave e sem senha, login direto como `root` desativado, usuários nominais, chaves com dono e expiração, e acesso administrativo por um ponto controlado, com registro.
3. Revise a rede: firewall com política de negar por padrão e regras mínimas por serviço, serviços restritos à interface necessária, e proteção contra tentativas repetidas de acesso.
4. Revise o sistema: permissões de arquivos sensíveis, montagens com opções restritivas, sincronização de horário, módulo de controle obrigatório de acesso (como SELinux ou AppArmor) ativo, parâmetros de kernel de rede, atualizações de segurança e remoção de pacotes e serviços sem uso.
5. Revise a observabilidade: logs do sistema e de autenticação enviados para fora do host, rotação, auditoria de comandos privilegiados, monitoramento de disco, memória e serviços, e backup do que não é reprovisionável.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o servidor.

## Parte 2 — Implementação e validação

1. Registre a configuração desejada como código (gerenciador de configuração ou imagem base), não como ajustes manuais, para reproduzir e auditar.
2. Aplique as mudanças de acesso e de rede por etapas, mantendo uma sessão aberta e um acesso alternativo (console do provedor) até validar uma nova conexão. Teste `sshd -t` e a regra de firewall antes de recarregar.
3. Ajuste as permissões e o isolamento de cada serviço, com usuário próprio sem privilégios, e restrições do gerenciador de serviços (como `NoNewPrivileges` e diretórios protegidos) quando aplicável.
4. Configure atualizações de segurança automáticas ou uma janela de manutenção documentada, e use [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) para o processo.
5. Valide com uma verificação de linha de base (por exemplo, perfil CIS com uma ferramenta de auditoria) antes e depois, teste o reinício do servidor e a restauração a partir do backup.

## Entrega

Entregue o inventário, a linha de base aplicada e seus desvios aceitos com justificativa, as mudanças feitas como código, os resultados da verificação antes e depois, o procedimento de acesso de emergência e de reversão e as pendências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um servidor web com SSH por senha e todas as portas abertas, ative chaves e desative senhas e `root` após confirmar um segundo acesso, feche o firewall deixando 22, 80 e 443, ative atualizações automáticas e confirme a melhora na verificação de linha de base.

## Skills relacionadas

- [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) para atualizações e fim de suporte.
- [container-runtime-hardening](../container-runtime-hardening/SKILL.md) para contêineres que rodam no host.
- [security-audit-logging](../security-audit-logging/SKILL.md) para o registro e a proteção de logs de auditoria.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
