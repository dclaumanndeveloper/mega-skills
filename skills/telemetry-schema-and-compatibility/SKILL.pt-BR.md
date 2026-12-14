---
name: telemetry-schema-and-compatibility
description: "Use when versioning telemetry schemas or migrating metric names, units, log fields, or span attributes without breaking consumers. Use para versionar contratos de telemetria e migrar nomes, unidades ou atributos preservando consultas, alertas e SLOs."
---

# Contratos e compatibilidade da telemetria

## Parte 1 — Leitura e planejamento

1. Inventarie produtores, coletores, armazenamento e consumidores como painéis, alertas, SLOs e integrações. Registre nomes, tipos, unidades, agregação e temporalidade dos sinais, campos obrigatórios, limites de cardinalidade e responsáveis. Confira convenções semânticas aplicáveis e proteja dados sensíveis.
2. Classifique mudanças pelo impacto nos consumidores, incluindo renomes, unidades, faixas de histogramas, atributos obrigatórios e mudanças de significado. Defina coexistência, reversão e critérios de retirada. Em modo somente leitura, entregue o contrato, o inventário de consumidores e o plano de migração.

## Parte 2 — Implementação e validação

1. Versione o contrato e adicione amostras representativas de métricas, logs e traces. Valide a saída dos produtores e as consultas esperadas no CI. Use versões explícitas ou nomes distintos para sinais incompatíveis. Para transformações no pipeline, consulte [opentelemetry-collector-configuration](../opentelemetry-collector-configuration/SKILL.md).
2. Implante consumidores e produtores em ordem compatível. Se houver emissão dupla, selecione uma representação por origem e normalize unidades antes de combinar agregações. Preserve limiares de alerta, semântica dos histogramas e denominadores dos SLOs. Confira se a reversão ainda alimenta os consumidores atuais.
3. Teste versões antiga, nova e mista, incluindo atributos ausentes e implantação parcial. Valide painéis, disparo e recuperação de alertas com dados representativos. Acompanhe a adoção e retire os sinais antigos após a migração dos consumidores e o fim da janela de reversão.
4. Entregue o contrato versionado, os testes de compatibilidade, as evidências da implantação, o procedimento de reversão e os consumidores pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Migre um histograma de latência de milissegundos para segundos com um novo nome. Converta faixas e limiares e confirme o mesmo resultado de alerta durante a implantação mista sem contar requisições duas vezes.

Em instalação parcial, use verificações equivalentes de pipeline e consultas e registre as pendências.
