---
name: dependency-license-compliance
description: "Use when auditing dependency licenses, generating third-party notices, or enforcing approved distribution policies in CI and releases. Use ao auditar licenças e automatizar verificações de distribuição."
---

# Licenças de dependências e conformidade de distribuição

## Parte 1 — Leitura e planejamento

1. Leia manifests, lockfiles, SBOMs e artefatos finais. Inventarie componentes diretos, transitivos, incorporados e presentes em imagens, incluindo recursos de terceiros quando distribuídos. Registre versão, origem, caminho de introdução e artefato afetado.
2. Compare metadados do pacote com textos de licença e avisos da versão efetivamente usada. Normalize identificadores e expressões SPDX, preservando alternativas, combinações e exceções. Registre evidência e encaminhe licenças ausentes, personalizadas ou conflitantes para revisão.
3. Identifique os canais de distribuição e consulte a política aprovada do projeto. Documente avisos, textos de licença e demais obrigações confirmadas para cada artefato. Encaminhe interpretações ou conflitos ao responsável jurídico. Quando a política não existir, registre a lacuna e peça uma decisão antes de adotar regras de bloqueio.
4. Entregue um relatório por componente e versão, com evidência, aplicabilidade, estado e ação recomendada. Encerre após o relatório quando o pedido for de auditoria.

## Parte 2 — Implementação e testes

1. Reutilize o inventário ou SBOM e a ferramenta de análise adotada. Versione as regras aprovadas, distinguindo licenças permitidas, bloqueadas e pendentes de revisão. Avalie expressões completas e registre exceções aprovadas com escopo, responsável, justificativa e vigência.
2. Configure o CI para revisar dependências novas ou alteradas e o fluxo de release para conferir os componentes presentes no artefato final. Diferencie violações da política, dados inconclusivos e falhas da ferramenta conforme as regras aprovadas.
3. Gere avisos de terceiros e inclua os textos de licença exigidos no local em que os consumidores recebem o artefato. Valide o conteúdo empacotado para cada variante distribuída e associe o inventário e os avisos à versão do release.
4. Teste casos de licença permitida, bloqueada, desconhecida e dupla, exceção vencida, dependência transitiva e componente incorporado. Confirme que os avisos produzidos estão presentes no artefato final.
5. Entregue a política implementada, o relatório, os avisos gerados, as evidências de teste e os casos pendentes de decisão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma biblioteca com licença incompatível com a distribuição do produto, gere o inventário de licenças, identifique o caminho da dependência, substitua ou obtenha autorização e adicione a verificação ao CI.

## Skills relacionadas

- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) para inventário e vínculo com o artefato.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para empacotamento e publicação.
- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) para avaliar licenças e fornecedores antes de adotar.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
