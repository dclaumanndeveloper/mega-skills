---
name: entity-resolution-and-record-linkage
description: "Use when records across data sources lack a common reliable identifier or may represent duplicate entities. Use ao identificar correspondências entre registros de fontes diferentes e avaliar vínculos ambíguos."
---

# Resolução de entidades entre fontes

## Parte 1 — Leitura e diagnóstico

1. Defina qual entidade precisa ser identificada, como pessoa, conta ou organização, e para qual finalidade. Mapeie o escopo de acesso e os identificadores por fonte, incluindo quais são únicos, compartilhados, reciclados ou incompletos. Trate ausência de um atributo como ausência de evidência.
2. Avalie normalização e geração de pares candidatos sem perder os valores originais autorizados. Defina regras de correspondência, evidências contraditórias e critérios para aceitação, rejeição e revisão. Um contato compartilhado, como o telefone de uma família, pode indicar candidatos sem provar identidade individual.
3. Prepare uma amostra rotulada com correspondências e não correspondências, incluindo casos ambíguos e dados ausentes. Defina o custo de um vínculo indevido e de uma correspondência perdida e os limites aceitáveis. Em modo somente leitura, entregue o diagnóstico e a proposta sem modificar vínculos ou fontes.

## Parte 2 — Implementação e validação

1. Implemente o vínculo com identificadores confiáveis quando disponíveis e use comparação de atributos para os casos restantes. Use apenas atributos autorizados e preserve os limites entre organizações. Registre separadamente os resultados de aceitação, rejeição e revisão com motivo e versão da regra. Ao agrupar registros, verifique conflitos no grupo inteiro antes de aceitar correspondências transitivas.
2. Versione o mapa entre identificadores das fontes e a entidade resolvida. Mantenha evidência e procedência suficientes para desfazer um vínculo, com acesso restrito e sem cópias desnecessárias de dados pessoais. Encaminhe casos ambíguos para revisão autorizada. Uma fusão de dados na fonte exige escopo, autorização e plano de reversão próprios.
3. Valide em uma amostra rotulada independente da usada para ajustar regras e limites. Meça precisão, cobertura de correspondências verdadeiras, falsos vínculos e correspondências perdidas. Inclua a perda de pares na geração de candidatos, a taxa de revisão e a variação por fonte ou qualidade dos atributos. Teste identificadores conflitantes, contatos compartilhados e reprocessamento.
4. Compare o mapa candidato com o anterior antes de disponibilizá-lo. Revise grupos que cresceram ou se dividiram e verifique o impacto nos consumidores. Use `data-lineage-catalog` para registrar a procedência e `cross-system-data-reconciliation` para comparar valores quando o vínculo já estiver estabelecido.

Entregue o contrato de identidade, as regras e limites, o mapa versionado ou proposto, os casos pendentes de revisão e as métricas da validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para unir cadastros de dois sistemas sem identificador comum, compare nome, data e endereço normalizados, classifique os pares como certos, prováveis ou ambíguos e envie os ambíguos para revisão manual.
