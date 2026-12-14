---
name: synthetic-media-provenance
description: "Use when recording or verifying provenance for AI-generated or edited media and preparing public disclosures. Use ao verificar a proveniência e rotular mídia gerada ou modificada por IA."
---

# Proveniência e transparência de mídia gerada por IA

## Parte 1 — Leitura e diagnóstico

1. Identifique o arquivo mestre, as versões de entrega e as imagens, vozes e cenas geradas ou modificadas por IA. Reúna as evidências disponíveis de origem e edição e registre o que ainda é desconhecido.
2. Consulte os requisitos atuais de divulgação de cada destino e identifique onde a declaração aparece ao público. Defina o texto, o idioma e a posição conforme o formato e a finalidade da publicação.
3. Determine quais formatos e ferramentas permitem anexar e verificar credenciais C2PA. Registre quem pode assinar e quais metadados podem ser públicos. Para pedidos de auditoria, entregue as lacunas e os critérios de aceite.

## Parte 2 — Implementação e validação

1. Mantenha um manifesto versionado com a referência do arquivo, o digest, a origem dos componentes e as transformações pertinentes. Para credenciais C2PA, use as alegações suportadas pela ferramenta e assine o arquivo de entrega após as edições.
2. Verifique a associação da credencial ao arquivo, o estado da assinatura e a identidade do assinante conforme a política de confiança. Registre separadamente alegações declaradas, evidências verificadas e lacunas. Uma assinatura válida demonstra a integridade das alegações associadas ao arquivo.
3. Prepare a divulgação pública conforme o canal, incluindo texto visível, descrição ou o campo oficial quando aplicável. Descreva de forma específica o que foi gerado ou alterado e evite expor dados privados da produção.
4. Após converter ou exportar, verifique novamente a credencial. Em publicações autorizadas, confira a declaração e a disponibilidade dos metadados na versão entregue pela plataforma. Se a plataforma remover as credenciais, registre a limitação e confirme a divulgação no canal de destino.
5. Entregue o manifesto, o resultado da verificação e o texto de divulgação por canal. Identifique as versões e verificações pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao publicar uma imagem gerada por IA, registre a ferramenta, o prompt e as edições, inclua os metadados de proveniência e a divulgação pública e verifique que a informação sobrevive à exportação.

## Referência e skills relacionadas

- [C2PA — Coalition for Content Provenance and Authenticity](https://c2pa.org/) para manifestos, assinaturas e verificação.
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md) para direitos de uso e registro de versões.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) para conferir o arquivo final.
- [image-production-and-editing](../image-production-and-editing/SKILL.md) para imagens geradas por IA e sua divulgação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
