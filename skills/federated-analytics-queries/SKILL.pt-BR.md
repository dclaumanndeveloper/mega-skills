---
name: federated-analytics-queries
description: "Use when analytics queries join independent data sources at read time and need bounds on consistency, transfer, or source load (e.g. query across several databases or APIs without copying data, cross-source join, independent sources). Use ao projetar e validar consultas federadas (p. ex.: consulta que cruza vários bancos ou APIs sem copiar dados, junção entre fontes independentes)."
---

# Consultas federadas entre fontes de dados

## Parte 1 — Leitura e diagnóstico

1. Escolha uma consulta piloto e inventarie fontes, conectores, proprietários e permissões. Declare o grão, as chaves, os tipos, a precisão, os fusos e as regras de comparação. Identifique quais dados podem ser transferidos e para onde.
2. Defina o contrato de consistência. Distinga data do fato de marca de ingestão. Documente a defasagem tolerável, como informar o corte de cada fonte e quando o resultado exige um snapshot comum comprovável. Defina o efeito de indisponibilidade, atraso e divergência de relógios. Diferencie ausência de linhas de ausência de evidência.
3. Estabeleça limites de latência, concorrência, transferência e impacto na origem. Avalie quando a frequência, consistência ou disponibilidade justificam uma visão materializada. Em modo somente leitura, entregue o mapa, os riscos e o plano de ensaio.

## Parte 2 — Implementação e validação

1. Configure conectores com acesso de leitura no escopo necessário. Aplique as permissões do consumidor à execução delegada, ao cache e aos arquivos intermediários. Revalide acesso e idade antes de usar resultados armazenados. Use `analytics-data-access-governance` para manter os controles no consumo.
2. Execute filtros, seleção de colunas e agregações na origem quando houver suporte e equivalência semântica. Confira o plano e as métricas por conector. Limite fan-out, concorrência e duração e propague cancelamento quando suportado. Meça o volume lido na origem, além do tamanho do resultado.
3. Normalize valores e valide cardinalidade e cobertura da junção. Use snapshots alinhados quando o contrato exigir. Para cortes independentes, exponha os cortes efetivos e verifique a tolerância. Se uma fonte obrigatória falhar, devolva o erro previsto. Se o contrato permitir saída parcial, identifique a fonte ausente e mantenha valores desconhecidos distintos de zero.
4. Compare o piloto com uma referência no mesmo recorte. Teste tipos, fuso, precisão, registros ausentes, duplicação na junção, atraso, falha da fonte, credencial restrita e cancelamento. Meça latência, bytes transferidos, custo e carga na origem. Use `database-performance-optimization` para ajustes locais e `read-models-and-projections` quando for preciso materializar resultados.

Entregue o mapa de fontes, o contrato de consistência, a consulta piloto ou proposta, os limites operacionais e as evidências dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para cruzar vendas de um banco com dados de um serviço externo, limite o volume transferido, defina o que acontece se uma fonte estiver lenta ou desatualizada e valide o resultado contra uma cópia de referência.
