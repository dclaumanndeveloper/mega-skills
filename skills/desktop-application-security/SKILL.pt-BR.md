---
name: desktop-application-security
description: "Use when securing native Windows, macOS or Linux desktop applications, including OS credential storage, per-user permissions, privileged helpers and local IPC. Use para proteger aplicativos desktop nativos, credenciais locais, permissões por usuário e comunicação entre processos no Windows, macOS ou Linux."
---

# Segurança de aplicativos desktop nativos

## Parte 1 — Leitura e avaliação

1. Identifique o aplicativo instalado, versões do sistema, tipo de pacote, perfis de usuário e limites de confiança entre interface, serviços em segundo plano e auxiliares privilegiados. Registre os direitos mínimos de cada operação.
2. Mapeie credenciais e dados sensíveis em configurações, arquivos temporários, logs, diagnósticos e backups. Confira políticas de acesso com evidências sanitizadas. Avalie o efeito da troca de conta, do encerramento da sessão e do bloqueio do cofre de credenciais.
3. Revise permissões da plataforma, acesso a arquivos e autorização para comunicação local entre processos por componente. Diferencie a identidade do sistema operacional da conta autenticada no aplicativo.
4. Em pedidos de revisão, trabalhe em modo somente leitura e entregue `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` por plataforma. Registre condições não verificadas.

## Parte 2 — Implementação e validação

1. Execute a interface com usuário comum. Limite auxiliares privilegiados a operações específicas, verifique a identidade do processo solicitante pelos mecanismos do sistema e autorize cada pedido conforme a conta e o recurso. Defina permissões explícitas e recuse com segurança operações indisponíveis.
2. Armazene credenciais no cofre adequado, como Gerenciador de Credenciais do Windows, Chaves do macOS ou Secret Service no Linux. Separe entradas por aplicativo e conta. Se o cofre estiver bloqueado ou indisponível, ofereça recuperação ou autenticação válida apenas na sessão. Evite gravar em texto simples e limpe as referências da sessão ao sair.
3. Para perfis existentes, confirme a migração para o cofre antes de remover cópias antigas. Permita repetir a operação após interrupções. Restrinja arquivos aos usuários previstos e exclua valores sensíveis dos diagnósticos.
4. Em perfis descartáveis com credenciais sintéticas, teste uso normal, troca de conta, acesso negado, cofre bloqueado, migração interrompida e reinício. Confirme que os fluxos autorizados funcionam e que os diagnósticos não contêm os segredos de teste.

## Entregáveis

Entregue matriz de permissões, alterações, evidências por sistema e verificações pendentes. Use [Distribuição desktop](../desktop-release-and-distribution/SKILL.md) para assinatura e [Apps desktop e extensões](../desktop-and-browser-extension-development/SKILL.md) para Electron e Tauri. Em instalação parcial execute verificações equivalentes e registre lacunas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Um app Qt oferece duas contas para o mesmo usuário do sistema. Guarde as credenciais de teste separadamente, troque de conta com o cofre bloqueado e confira se o app solicita autenticação sem reutilizar a sessão anterior. Reabra após desbloquear e confirme que cada conta recupera apenas sua própria entrada.
