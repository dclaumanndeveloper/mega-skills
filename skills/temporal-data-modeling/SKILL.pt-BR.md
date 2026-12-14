---
name: temporal-data-modeling
description: "Use when facts have business validity periods and historical queries must account for when a fact or correction was recorded. Use ao modelar vigência, histórico bitemporal ou correções retroativas."
---

# Modelagem de dados temporais

## Parte 1 — Leitura e diagnóstico

1. Identifique as entidades e perguntas históricas. Diferencie quando um fato vale no negócio de quando o sistema passou a conhecê-lo. Use apenas o eixo de vigência quando a consulta histórica dispensar o conhecimento disponível em um instante passado. Use os dois eixos quando for preciso reproduzir decisões, cotações ou relatórios anteriores a uma correção.
2. Defina a chave do fato, a granularidade, o fuso das datas de negócio e a origem confiável do instante de registro. Documente limites de intervalo, lacunas permitidas e regras de sobreposição. Quando um único valor puder valer por chave, exija unicidade para a mesma combinação de vigência e momento de registro.
3. Inventarie o histórico disponível e indique a partir de quando ele pode ser consultado com confiança. Documente correções retroativas, exclusões, retenção e as consultas que precisam preservar o conhecimento original. Em modo somente leitura, entregue o modelo e os casos de validação.

## Parte 2 — Implementação e validação

1. Modele intervalos de vigência e, quando exigido, de registro. Declare a convenção de limites, como início inclusivo e fim exclusivo. Reutilize o suporte temporal do banco quando ele tiver as garantias necessárias. Proteja invariantes por restrição ou serialização na mesma fronteira transacional da escrita.
2. Ao corrigir um período retroativo, encerre a versão anterior no eixo de registro e grave, na mesma transação, os segmentos corrigidos e os segmentos inalterados necessários à cobertura. Preserve o vínculo entre revisões. Em conflito concorrente, releia as versões e reavalie a correção. Evite atribuir ao histórico importado um instante de registro sem evidência.
3. Exponha consultas com data de vigência e corte de registro explícitos. Para reproduzir um relatório, preserve ambos os parâmetros e as revisões de outras fontes ou regras que afetem o resultado. Por exemplo, uma correção de preço registrada em março pode mudar a visão atual de fevereiro, mantendo o preço visível ao relatório emitido em fevereiro.
4. Teste limites, lacunas, intervalos abertos, correções parciais, gravações concorrentes e consultas antes e depois do registro da correção. Confirme que o relatório original é reproduzível quando suas dependências estão disponíveis. Meça o custo das consultas e o crescimento do histórico. Use `database-modeling` para o esquema geral e `read-models-and-projections` se for necessário materializar consultas.

Entregue o modelo, os contratos de escrita e consulta, o período coberto e as evidências de correção retroativa e reprodução histórica.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para a tabela de preços, guarde a vigência do preço e o instante em que ele foi registrado, de modo que a pergunta "qual preço valia em 10 de março, segundo o que sabíamos em 15 de março?" tenha resposta, e que uma correção retroativa crie uma nova versão em vez de apagar a anterior.

## Skills relacionadas

- [time-series-data-modeling](../time-series-data-modeling/SKILL.md) para modelar séries temporais.
- [reference-data-management](../reference-data-management/SKILL.md) para gerir dados de referência com vigência.
- [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) para fusos e horário de parede.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
