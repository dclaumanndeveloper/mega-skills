---
name: desktop-and-browser-extension-development
description: "Use when building or reviewing desktop apps (Electron, Tauri) or browser extensions (Manifest V3): process isolation, permissions, IPC, packaging, code signing, auto-update, and store submission. Use para desenvolver ou revisar apps desktop (Electron, Tauri) e extensões de navegador (Manifest V3): isolamento de processos, permissões, IPC, empacotamento, assinatura, atualização automática e publicação em lojas."
---

# Apps desktop e extensões de navegador

Esta skill trata de **aplicações instaladas no dispositivo do usuário** (desktop e extensões). Apps Android e iOS ficam em `../mobile-app-security/SKILL.md` e `../mobile-release-and-distribution/SKILL.md`, a arquitetura de plugins de uma aplicação hospedeira em `../plugin-extension-architecture/SKILL.md`, cabeçalhos de resposta web em `../browser-security-headers/SKILL.md` e a publicação de bibliotecas em `../release-versioning-and-publishing/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Identifique o tipo e o alvo: framework (Electron, Tauri ou outro), navegadores e sistemas suportados, versão do manifesto da extensão, canal de distribuição (loja, instalador próprio) e quem atualiza o app.
2. Mapeie a superfície de ataque: processo principal e processos de interface, ponte entre eles (IPC, `contextBridge`, comandos Tauri), conteúdo remoto carregado, protocolos e links profundos, acesso a arquivos e a processos do sistema, e, em extensões, scripts de conteúdo, service worker e páginas da extensão.
3. Revise o princípio do menor privilégio: isolamento de contexto, desativação de integração com Node em conteúdo não confiável, lista fechada de comandos expostos, CSP, validação dos dados que cruzam o IPC e permissões da extensão pedidas só quando necessárias (prefira permissões opcionais e hosts específicos a `<all_urls>`).
4. Revise armazenamento e segredos: tokens no cofre do sistema em vez de arquivos ou `localStorage`, dados locais protegidos e nenhum segredo embutido no pacote, que sempre pode ser inspecionado. Cheque dependências conforme `../sbom-and-artifact-provenance/SKILL.md`.
5. Revise a distribuição: assinatura de código e notarização por sistema, canal e verificação de integridade da atualização automática, política de reversão e requisitos da loja, incluindo política de privacidade e justificativa de cada permissão.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar código nem publicar.

## Parte 2 — Implementação e validação

1. Aplique as correções de menor privilégio: isolamento de contexto, ponte mínima e validada, CSP restritiva, remoção de permissões e hosts desnecessários e bloqueio de navegação e de abertura de janelas para origens não confiáveis.
2. Configure o empacotamento reproduzível por sistema, a assinatura e a notarização com chaves fora do repositório, conforme `../secrets-and-credential-management/SKILL.md`, e atualizações assinadas com verificação no cliente e plano de reversão.
3. Teste o app empacotado, não só o modo de desenvolvimento: primeira execução, atualização de uma versão anterior, falta de rede, múltiplos perfis e, em extensões, o ciclo de vida do service worker (que pode ser encerrado a qualquer momento) e a migração de dados entre versões.
4. Teste o abuso: conteúdo remoto malicioso tentando usar o IPC, caminhos com `..`, URLs inesperadas e mensagens de páginas não autorizadas.
5. Prepare a publicação: descrição fiel das permissões, política de privacidade, notas de versão e canal de testes antes do lançamento geral.

## Entrega

Entregue os achados, as correções aplicadas, o resultado dos testes no pacote final, a configuração de assinatura e atualização (sem segredos) e as pendências por sistema ou loja.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um app Electron que carrega páginas remotas e expõe `ipcRenderer` inteiro à interface: ative o isolamento de contexto, exponha apenas dois canais validados pela ponte, restrinja a navegação a uma lista de origens e teste, no instalador assinado, que uma página não autorizada não consegue chamar o IPC.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
