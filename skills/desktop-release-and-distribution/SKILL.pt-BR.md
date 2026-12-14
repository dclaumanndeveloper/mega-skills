---
name: desktop-release-and-distribution
description: "Use when shipping native Windows, macOS, or Linux desktop installers through a store, download site, or update feed, including MSIX/MSI, Developer ID notarization, and Linux repository packages. Use ao distribuir instaladores desktop nativos para Windows, macOS ou Linux por loja, download direto ou canal de atualização."
---

# Empacotamento, assinatura e distribuição de aplicativos desktop

## Parte 1 — Leitura e planejamento

1. Mapeie sistemas e arquiteturas, identidade do pacote, escopo da instalação, versões estáveis atuais, comportamento do atualizador e destinos. Registre as ferramentas de build, a identidade de assinatura por referência segura e o responsável por cada canal.
2. Selecione formatos e verificações de confiança conforme o canal e a base já instalada.

| Alvo | Empacotamento e verificação |
| --- | --- |
| Windows | Escolha MSIX ou MSI conforme o projeto. Para distribuição direta, verifique identidade do publicador, assinatura e carimbo de tempo. Confirme o comportamento por usuário ou por máquina. |
| macOS | Na distribuição direta, assine com a identidade Developer ID apropriada, envie para notarização e anexe o comprovante ao artefato quando o formato for compatível. Na Mac App Store, verifique a assinatura exigida pela loja e os entitlements. |
| Linux | Escolha o pacote conforme as distribuições ou a loja atendidas. Para repositórios DEB/RPM, verifique os metadados e a cadeia de confiança do gerenciador de pacotes. Para download direto, valide a assinatura publicada ou o checksum autenticado. |

3. Planeje instalação limpa, atualização a partir das versões suportadas, interrupções e recuperação após migração. Defina critérios para promover a versão e diferencie clientes já migrados daqueles que ainda podem permanecer na versão anterior.
4. Em modo somente leitura, entregue a matriz e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o CI ou o estado da publicação.

## Parte 2 — Implementação e validação

1. Gere os builds a partir de uma revisão rastreável e registre versão, sistema, arquitetura, identidade do pacote e digest final após assinatura e notarização. Injete credenciais pelo cofre de segredos existente. Verifique o artefato final pelos mecanismos de confiança da plataforma.
2. Em ambientes limpos, teste instalação, primeira execução, atualização com dados representativos, interrupção e desinstalação quando aplicável. Use [Testes de ponta a ponta para desktop](../desktop-end-to-end-testing/SKILL.md) para as jornadas. Se a migração impedir o retorno à versão anterior, teste um build de recuperação compatível ou uma restauração verificada sobre uma cópia. Mantenha o instalador anterior para clientes compatíveis.
3. Prepare artefatos imutáveis por versão e plataforma. Ao retomar, consulte o estado do envio e a identidade do artefato no destino, conclua apenas o que falta e pare se o digest divergir. Verifique os artefatos remotos antes de publicar os metadados do canal ou use a promoção em etapas oferecida pela loja.
4. Para publicações autorizadas, promova os artefatos validados a um público de teste ou limitado quando houver suporte. Baixe a versão pelo canal de destino e verifique versão, assinatura e seleção de artefato no cliente. Amplie a distribuição depois que os critérios definidos forem atendidos.
5. Ensaie a interrupção da promoção, a retirada de uma atualização com falha quando possível e a recuperação de clientes que já atualizaram. Verifique os metadados conforme vistos pelos clientes após a renovação do cache. Entregue identificadores dos artefatos, evidências, estado da distribuição e pendências por alvo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o CI parar após enviar um instalador Windows assinado, localize o pacote pela versão e confirme o digest antes de retomar os outros alvos. Mantenha o canal estável na versão anterior até validar toda a matriz. Se o novo build modificar dados locais de forma incompatível, ensaie a recuperação com um build compatível ou uma restauração testada antes da promoção.

Use [Versionamento e publicação de releases](../release-versioning-and-publishing/SKILL.md) para as convenções compartilhadas de publicação. Em uma instalação parcial, aplique verificações mínimas equivalentes e registre as pendências.
