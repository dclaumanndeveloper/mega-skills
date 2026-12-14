---
name: address-validation-and-geocoding
description: "Use when normalizing, validating, or geocoding postal addresses with country rules, match confidence, and precision. Use para normalizar, validar ou geocodificar endereços com regras por país, confiança e precisão."
---

# Validação e geocodificação de endereços

## Parte 1 — Leitura e planejamento

1. Identifique países suportados, componentes necessários e precisão aceitável por uso. Defina resultados distintos para validade sintática, correspondência no provedor e precisão da coordenada. Confira cobertura, cotas, privacidade e termos de armazenamento.
2. Mapeie exemplos de endereços incompletos, ambíguos e sem correspondência. Documente o que exige confirmação do usuário ou revisão humana. Em modo somente leitura, entregue o contrato de dados e o plano de validação.

## Parte 2 — Implementação e validação

1. Normalize conforme as regras locais e preserve os valores enviados quando autorizado. Mapeie respostas do provedor para uma classificação documentada de precisão e registre proveniência e data de validação. Trate resultados múltiplos, aproximados ou de baixa confiança conforme a política.
2. Respeite limites do provedor e use cache quando autorizado. Proteja endereços brutos em logs. Diferencie timeout ou limite de taxa de ausência de correspondência e preserve revisões humanas de sobrescrita automática.
3. Teste acentos, complementos, formatos postais, vias ambíguas, falhas do provedor e coordenadas de precisão conhecida. Use a skill de modelagem geoespacial para armazenamento e consultas. Entregue regras, mapeamento do provedor, evidências e lacunas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Exija correspondência confirmada no nível do imóvel para entregas e encaminhe resultados no centroide do código postal para revisão.

- [geospatial-data-modeling-and-queries](../geospatial-data-modeling-and-queries/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
