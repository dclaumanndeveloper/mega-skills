---
name: mobile-release-and-distribution
description: "Use when planning, signing, building, or distributing Android and iOS test releases through Google Play testing tracks or TestFlight. Use ao preparar builds móveis assinados e distribuí-los para testadores."
---

# Build, assinatura e entrega de aplicativos móveis

## Parte 1 — Leitura e planejamento

1. Leia os perfis de build e o pipeline. Identifique as variantes Android e iOS, application IDs, bundle identifiers, ambientes e a origem da versão e do número de build.
2. Inventarie certificados, perfis de provisionamento, chave de upload Android e credenciais de publicação por referência segura. Confirme validade, responsabilidades, escopos e compatibilidade com o app e o canal. Registre apenas metadados necessários.
3. Defina grupos e faixas de teste, critérios de aceite e etapas de revisão, quando aplicáveis. Mapeie como retomar envios parciais e verificar se um build já chegou ao destino. Em pedidos de auditoria, entregue o plano e encerre.

## Parte 2 — Implementação e testes

1. Reutilize o fluxo do projeto, como EAS, Fastlane, Gradle ou Xcode. Gere o build a partir de revisão identificável e configure números de build compatíveis com o histórico de cada loja. Preserve a associação entre commit, ambiente, versão e artefato.
2. Injete credenciais pelo mecanismo de segredos do CI. Valide a assinatura, o identificador do pacote, a versão e a configuração de ambiente antes de enviar. Para Google Play, confira a chave de upload e o estado de Play App Signing quando usado. Para iOS, confira equipe, perfil e entitlements.
3. Use simulação ou validação local quando disponível. Para envios autorizados, selecione explicitamente o app e o grupo do TestFlight ou a faixa de teste do Google Play. Em retentativas, consulte o estado remoto antes de repetir o envio ou atribuir outro número.
4. Acompanhe o processamento na loja e confirme a disponibilidade para o grupo ou a faixa escolhida. Registre separadamente upload, processamento, revisão e distribuição. Valide a instalação e uma jornada básica com uma conta de teste quando disponível.
5. Entregue a configuração, os comandos, os identificadores dos builds e as evidências por plataforma. Registre as validações pendentes e como interromper a distribuição de um build de teste se necessário.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para entregar uma versão a testadores, gere o build assinado para cada plataforma, publique na faixa de testes (Google Play) ou no TestFlight e confirme a instalação em um dispositivo real.

## Referência e skills relacionadas

- [Vercel Agent Skills — Deploy to Vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/deploy-to-vercel) para o padrão de verificar o destino e o resultado de uma entrega, adaptado aqui ao TestFlight e ao Google Play.
- [mobile-end-to-end-testing](../mobile-end-to-end-testing/SKILL.md) para validar jornadas no build instalável.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) para gestão das credenciais de assinatura e upload.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
