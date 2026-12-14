---
name: ai-system-improvement
description: Use when diagnosing, evaluating, or improving existing AI systems, including LLM assistants, agents, RAG pipelines, and traditional machine learning models. Use também para diagnosticar, avaliar ou melhorar sistemas de IA, LLMs, RAG, agentes e modelos de ML.
---

# Aprimoramento de sistemas de IA

Diagnostique o comportamento atual, implemente mudanças sustentadas por evidência e entregue uma comparação reproduzível. A melhoria deve atender ao objetivo da tarefa e aos limites de qualidade, custo, latência e segurança.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Estabelecer a referência

- Identifique as tarefas dos usuários, erros recorrentes, contratos de entrada e saída e limites operacionais. Defina antes dos experimentos a métrica principal, os recortes críticos e os limites aceitáveis para promoção e reversão.
- Registre a revisão do código, modelos, prompts, parâmetros, ferramentas, corpus ou datasets e configuração da infraestrutura. Crie casos representativos com exemplos de sucesso, falha e borda. Reserve casos independentes para a avaliação final e proteja dados sensíveis.
- Execute a versão atual sob condições registradas. Guarde evidências, custo, latência e resultados por tarefa ou coorte. Documente amostra, variabilidade e casos que dependem de julgamento humano.

## 2. Diagnosticar e implementar

| Sistema | Onde investigar e o que ajustar |
| --- | --- |
| LLM | Examine prompt, contexto, modelo, parâmetros, formato, tokens e chamadas repetidas. Teste alterações isoladas quando possível. Verifique qualidade das respostas, uso de ferramentas, falhas de formato e comportamento quando faltarem dados. |
| RAG | Meça se o recuperador encontra os trechos corretos e se as permissões são aplicadas. Depois verifique se cada afirmação relevante é sustentada pela fonte citada. Teste segmentação, metadados, busca, reranking e montagem do contexto conforme a causa. Use avaliações distintas para ausência de evidência e para evidência presente com resposta incorreta. |
| Agentes | Inspecione passos, decisões de ferramenta, estados, falhas, reprises e efeitos externos. Teste permissões, limites de execução, entradas não confiáveis e recuperação segura. Preserve ações que exigem autorização humana. |
| ML tradicional | Use [machine-learning-development](../machine-learning-development/SKILL.md). Investigue qualidade dos dados, vazamento, drift, atributos, calibração e limiares. Compare por coorte e reporte tamanho e incerteza, especialmente em grupos pequenos. |

- Priorize a menor mudança que resolve a causa observada. Compare candidatos com orçamento e condições equivalentes. Antes de recorrer a ajuste fino, esgote prompt, contexto e RAG: ele serve melhor a estilo, formato e comportamento estáveis que a conhecimento que muda. Use-o quando houver exemplos adequados, revisados e separados do conjunto de avaliação, e evidência de que o ganho compensa o custo de treino, de versionamento e de reavaliação a cada troca do modelo-base.
- Preserve contratos e integre a mudança pelo ponto de entrada normal. Registre diffs, versões de artefatos e configurações, incluindo como reverter.

## 3. Avaliar e entregar

- Execute avaliações de regressão e o conjunto reservado nas configurações comparáveis. Repita avaliações quando a saída for estocástica. Use critérios verificáveis e revisão humana amostral para qualidade subjetiva ou casos críticos. Se usar um LLM avaliador, compare seu julgamento com exemplos revisados.
- Compare sucesso por tarefa, qualidade das fontes, erros, custos por tarefa concluída e latência, incluindo percentis quando disponíveis. Registre tamanhos de amostra, dispersão e regressões mesmo se a média subir.
- Entregue as alterações e um relatório com causas, hipóteses testadas, comparação antes e depois, limitações e decisão por candidato, reportando os achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Promova apenas se atender aos critérios definidos. Para implantação autorizada, use amostragem de tráfego ou implantação gradual e monitore os limites de reversão. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se as citações do RAG piorarem e o custo subir, fixe o corpus e os casos de avaliação. Verifique se a fonte correta já estava entre os trechos recuperados. Quando estava presente, teste seleção de contexto e geração com os mesmos documentos. Quando estava ausente, teste recuperação. Compare a sustentação das citações, o custo e a latência antes de promover uma alteração.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
