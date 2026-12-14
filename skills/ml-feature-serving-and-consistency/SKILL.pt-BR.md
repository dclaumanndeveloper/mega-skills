---
name: ml-feature-serving-and-consistency
description: "Use when serving machine-learning features in batch or online with freshness, fallback, and training-serving consistency checks. Use para servir atributos de ML em lote ou tempo real e validar atualização, fallback e consistência entre treino e inferência."
---

# Disponibilização e consistência de atributos de ML

## Parte 1 — Leitura e planejamento

1. Inventarie consumidores, chaves de entidade, versões de transformações, origens, tipos, horários dos fatos, materialização e disponibilidade. Combine metas de atualização e latência por grupo e diferencie atributo ausente, desatualizado e valor padrão explícito.
2. Mapeie os caminhos de inferência online, em lote e de treino. Documente diferenças de transformação e disponibilidade de entradas. Defina acesso autorizado, fallbacks validados com o modelo consumidor e o que fazer quando um atributo estiver inutilizável. Em modo somente leitura, entregue o contrato de atributos e as verificações de paridade.

## Parte 2 — Implementação e validação

1. Reutilize definições versionadas ou transformações compartilhadas quando aplicável. Materialize atributos em lote e online com chaves estáveis, metadados de versão e tempo e atualizações idempotentes. Impeça que registros atrasados sobrescrevam valores mais novos conforme as regras de ordenação escolhidas.
2. Resolva atributos para a versão do modelo e valide sua atualidade na leitura. Diferencie ausência e desatualização na telemetria. Use um fallback compatível com o modelo ou recuse a inferência quando faltar um atributo crítico, conforme o contrato.
3. Use [point-in-time-training-data](../point-in-time-training-data/SKILL.md) para a reconstrução temporal. Compare atributos servidos e transformações de treino nas mesmas chaves, versões e cortes de disponibilidade. Registre divergências, tolerâncias, amostragem e observações ausentes.
4. Teste atualizações atrasadas e duplicadas, valores antigos e ausentes, falha do armazenamento online, coexistência de versões, promoção e reversão. Meça latência de cauda e atualidade. Entregue os contratos, a configuração de disponibilização, os resultados de paridade e os limites operacionais.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Sirva a contagem de atividade dos últimos sete dias de um recomendador, online e em lote. Compare o mesmo usuário e corte e confirme que o modelo online usa o fallback validado quando os dados ultrapassam o limite de atualização.

Em instalação parcial, use verificações temporais equivalentes e registre as pendências.
