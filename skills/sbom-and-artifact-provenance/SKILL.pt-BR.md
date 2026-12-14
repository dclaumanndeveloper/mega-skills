---
name: sbom-and-artifact-provenance
description: "Use when generating release SBOMs, signing artifacts, or producing and verifying build provenance. Use ao gerar SBOMs, assinar artefatos e verificar a proveniência de builds."
---

# SBOM e assinatura de artefatos de release

## Parte 1 — Leitura e planejamento

1. Leia os workflows de build e release, os manifests e os destinos dos artefatos. Inventarie pacotes, binários e imagens efetivamente distribuídos e identifique o commit, o pipeline e o digest de cada saída.
2. Defina o formato do SBOM, SPDX ou CycloneDX, e seu escopo por tipo de artefato. Identifique dependências transitivas, componentes embutidos e pacotes do sistema que devem aparecer, além das limitações conhecidas da ferramenta.
3. Defina quais repositórios, workflows, identidades, emissores e referências são confiáveis. Documente onde guardar SBOMs, assinaturas e atestações e onde a verificação deve bloquear a promoção ou instalação.
4. Entregue o inventário, as lacunas com evidências e o plano de implantação. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Gere o SBOM a partir do artefato final ou de metadados de build que representem os componentes distribuídos. Valide o documento contra seu esquema e compare uma amostra com o conteúdo empacotado. Associe o documento à versão e ao digest do artefato.
2. Assine o digest imutável com o mecanismo da plataforma ou uma ferramenta como Sigstore. Restrinja a emissão a identidades autorizadas de CI. Use credenciais de curta duração quando disponíveis ou chaves protegidas por um serviço de gestão de chaves.
3. Emita a atestação de proveniência no contexto do build, com digest de saída, origem do código, revisão e identidade do construtor. Preserve a vinculação por digest ao publicar ou promover o artefato, mantendo credenciais e outros dados sensíveis fora dos metadados.
4. Configure o consumidor ou o CI para verificar o digest, a assinatura, o emissor, a identidade esperada e as alegações de proveniência exigidas antes de utilizar o artefato. Defina como registrar falhas e recuperar uma publicação parcial ou uma identidade revogada.
5. Valide um artefato correto e, com amostras descartáveis, confirme a rejeição de artefatos alterados, assinaturas ausentes, identidade fora da política e atestação vinculada a outro digest. Verifique que todas as variantes publicadas têm a documentação e as evidências exigidas.
6. Entregue as configurações, a política de confiança e os resultados dos testes, com comandos de verificação e limitações observadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para cada release, gere o SBOM, assine o artefato, publique a proveniência do build e verifique a assinatura e a origem antes de promover o artefato para produção.

## Skill relacionada

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para versionamento, empacotamento e publicação de releases.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
