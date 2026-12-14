---
name: pwa-installation-and-updates
description: "Use when implementing installable web apps and validating manifest settings or service worker update lifecycles. Use para implementar aplicativos web instaláveis e validar manifesto ou atualizações do service worker."
---

# Instalação e atualização de PWAs

## Parte 1 — Leitura e planejamento

Inventarie navegadores alvo, caminhos de instalação, escopo do service worker, artefatos de release e fluxos com alterações não salvas. Defina o comportamento de instalação e como atualizar com várias abas abertas. Em modo somente leitura, entregue o plano de compatibilidade e release.

## Parte 2 — Implementação e validação

1. Configure HTTPS e manifesto web com identidade estável, escopo, URL inicial, modo de exibição e ícones adequados. Oriente a instalação em plataformas sem prompt programático e preserve o uso normal pelo navegador.
2. Versione ativos em cache e mantenha compatibilidade entre versões do worker e da aplicação durante a publicação. Detecte atualização em espera e ative em momento seguro, coordenando abas abertas e preservando trabalho não salvo. Evite cache de respostas personalizadas sem isolamento e regras explícitas do projeto. Documente como recuperar um release em cache com falha.
3. Teste primeira abertura, abertura pelo ícone instalado, várias abas, trabalho não salvo, atualização a partir de versão anterior e recuperação nos navegadores suportados. Entregue mudanças de manifesto e worker, procedimentos de atualização e recuperação e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Instale um painel, abra duas janelas e confirme que o novo release é ativado sem perder um rascunho.

## Skill relacionada

- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
