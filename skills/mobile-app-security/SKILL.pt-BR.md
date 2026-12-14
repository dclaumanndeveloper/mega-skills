---
name: mobile-app-security
description: "Use when auditing or hardening Android and iOS apps for local data storage, transport trust, deep links, device integrity, and release binary protection. Use para auditar e proteger apps Android e iOS quanto a armazenamento local, confiança na rede, deep links, integridade do dispositivo e proteção do binário."
---

# Segurança de aplicativos móveis

## Parte 1 — Leitura e diagnóstico

1. Identifique plataformas, versões mínimas, frameworks (nativo, React Native, Flutter), SDKs de terceiros, permissões declaradas e o que o app guarda no aparelho. Considere que o binário e o dispositivo estão sob controle do usuário e de um possível atacante, e que o segredo embutido no app deve ser tratado como público.
2. Examine armazenamento local: tokens, chaves, cache, bancos, logs, capturas de tela, backups do sistema e área de transferência. Verifique uso de Keychain e Keystore, classes de proteção, dados sensíveis em texto claro e o que sobrevive a logout, troca de conta e desinstalação.
3. Examine a comunicação: TLS obrigatório, validação de certificados, pinning quando justificado e sua estratégia de rotação, e dados sensíveis em URLs ou logs. Examine pontos de entrada: deep links e universal links, intents e esquemas personalizados, WebViews, componentes exportados e extensões, e confirme que cada um valida origem e parâmetros.
4. Avalie a postura do binário e do dispositivo: segredos de API embutidos, modo de depuração, ofuscação e redução de código, detecção de root ou jailbreak e atestação de integridade. Trate esses controles como camadas de aumento de custo, não como fronteira de confiança: decisões de autorização ficam no servidor.

Em **modo somente leitura**, entregue a matriz `superfície | dado ou ação sensível | controle existente | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Marque como `Pendente de verificação` o que exigir aparelho físico ou build assinado.

## Parte 2 — Implementação e validação

1. Guarde segredos de sessão em Keychain ou Keystore com a classe de proteção mínima adequada. Evite dados sensíveis em preferências comuns, bancos sem proteção, logs e backups. Apague credenciais no logout e na troca de conta. Remova chaves de API privilegiadas do app e use um backend como intermediário.
2. Exija TLS, desative tráfego em texto claro e configure a confiança de certificados conforme o framework. Se usar pinning, fixe a chave pública com ao menos uma chave de reserva e um plano de rotação e de reversão, para que um certificado novo não torne o app inutilizável.
3. Valide origem, esquema e parâmetros em deep links, intents e WebViews. Restrinja componentes exportados, desative JavaScript e acesso a arquivos em WebViews que não precisem deles e peça reautenticação antes de ações sensíveis acionadas por link.
4. Em builds de release, desative depuração, ative a redução de código e a ofuscação adequadas e proteja as chaves de assinatura conforme `../secrets-and-credential-management/SKILL.md`. Use atestação de integridade como sinal para o servidor decidir risco, com degradação definida quando a atestação falhar.
5. Valide em aparelhos e emuladores de teste com dados sintéticos e contas de teste. Inspecione o armazenamento após o uso, o tráfego com um proxy de teste autorizado, o comportamento com certificado inválido e com deep links malformados, e o app em dispositivo com root ou jailbreak de laboratório. Transforme cada caso confirmado em teste automatizado.

## Entrega

Entregue a matriz de superfícies, as configurações por plataforma, as evidências dos testes e o plano de rotação de pinning e de reversão. Registre versões, SDKs e dispositivos ainda não verificados. Analise apps de terceiros somente com autorização.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um app com login por token, confirme que o token fica no Keychain e no Keystore e que o backup do sistema não o inclui. Teste um deep link de redefinição com parâmetros adulterados e verifique que o servidor recusa o token depois do logout.

Consulte `../authentication-and-session-management/SKILL.md` para sessões e `../mobile-release-and-distribution/SKILL.md` para assinatura e distribuição. Use `../mobile-end-to-end-testing/SKILL.md` para automatizar os testes. Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

## Skills relacionadas

- [native-ios-android-development](../native-ios-android-development/SKILL.md) para desenvolver o app nativo com boa arquitetura.
