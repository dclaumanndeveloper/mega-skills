---
name: release-versioning-and-publishing
description: "Use when automating software releases, publishing libraries and SDK packages to npm or other registries, checking published artifact integrity and resuming partial publication. Use ao planejar versionamento, changelogs e publicação automatizada de aplicações, bibliotecas e SDKs, conferir versões no registro e retomar publicação parcial."
---

# Versionamento e publicação automatizada de releases

## Parte 1 — Leitura e planejamento

1. Leia as tags, os manifests, o histórico de releases, o CI e os destinos de publicação. Identifique os artefatos de aplicação e os pacotes distribuídos, seus consumidores e a fonte de verdade das versões.
2. Defina versionamento semântico onde houver um contrato público, canais estáveis e de pré-lançamento e tratamento de mudanças incompatíveis. Em monorepos, documente quando pacotes compartilham uma versão ou seguem versões independentes.
3. Mapeie o fluxo do commit ao artefato e registre pré-condições, permissões, verificações e recuperação de falhas. Defina como identificar quais destinos já receberam uma versão após uma publicação parcial.
4. Entregue o plano, os exemplos de incremento de versão e os critérios de aceite. Em pedidos de revisão, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize os workflows e ferramentas existentes. Prepare a versão, a tag e as notas de lançamento a partir do mesmo commit. Registre mudanças incompatíveis, instruções de migração e a origem do artefato.
2. Para aplicações, gere e valide os artefatos correspondentes à versão. Publique artefatos identificáveis e imutáveis e, quando houver promoção entre ambientes, reutilize o artefato validado. Documente como voltar a uma versão anterior e como alterações de dados afetam essa reversão.
3. Para bibliotecas e SDKs, valide o manifesto, os arquivos empacotados e a instalação em um projeto limpo. Confira dependências internas e publique em ordem compatível. Use canais de pré-lançamento quando necessário e diferencie a versão imutável do apontador do canal.
4. Separe as verificações de PR da etapa de publicação. Restrinja credenciais ao destino e ao contexto autorizado. Trate reexecuções consultando os destinos e verificando a identidade do artefato já publicado. Em divergência, interrompa e registre a versão afetada para recuperação.
5. Teste incremento de versão, geração de notas, pré-lançamento, empacotamento, falha parcial e reexecução em modo de simulação ou ambiente autorizado. Faça a publicação externa somente com autorização e verifique versões, artefatos e canais em cada destino após publicar.
6. Entregue as alterações, evidências dos testes e instruções para retomar um release, publicar uma versão corretiva ou reverter a promoção.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Publicação automática no npm

1. No projeto alvo, configure o CI para uma tag protegida ou merge de release autorizado. Confira commit aprovado, versão exata, nome, registro, visibilidade e canal. Serialize por pacote. Em PRs, execute apenas validações sem permissão de publicação.
2. Em ambiente sem credenciais de publicação, instale pelo lockfile, teste, compile e execute `npm pack --json`. Inspecione a lista de arquivos contra a lista permitida e exclua segredos. Registre integrity e teste o .tgz em consumidor limpo. Transfira o artefato imutável e confira seu resumo antes de publicar.
3. Configure Trusted Publishing no npm para o repositório, workflow e ambiente autorizados. Verifique suporte do executor e CLI ao OIDC. No GitHub Actions, limite `id-token: write` ao job de publicação, com `contents: read`. Não execute scripts do projeto nesse job. Se faltar configuração, informe a pendência sem expor tokens.
4. Compare `npm view "$NAME@$VERSION" dist.integrity` no registro confirmado. Se já existir, exija integridade igual e confira o canal. Falhas de rede ou autenticação bloqueiam o envio. Confirmada a ausência, execute `npm publish "$TGZ" --ignore-scripts --registry "$REGISTRY" --access "$ACCESS" --tag "$CHANNEL"` com valores validados e proveniência quando suportada. Em simulação acrescente `--dry-run`.
5. Confira integridade remota, dist-tags e instalação da versão exata. Nunca reutilize uma versão. Para reverter a promoção, restaure o canal anterior com autorização.

### Exemplo

Para publicar uma biblioteca, derive a versão semântica dos commits, gere o changelog, publique a partir da CI com credencial de curto prazo, verifique o pacote em um projeto limpo e tenha um procedimento para identificar e corrigir uma publicação parcial em um dos registros.

## Skills relacionadas

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-readiness-review](../release-readiness-review/SKILL.md) para critérios de prontidão antes de publicar.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) para gerar e validar clientes de API.
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) para construir e publicar pacotes Python a partir do pyproject.toml.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
