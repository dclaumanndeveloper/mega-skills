---
name: differential-testing-and-migration-validation
description: "Use when comparing implementations during refactoring, library replacement, or service and stack migrations (e.g. behavior parity after a rewrite or library swap, old versus new output comparison, validate a migration). Use ao implementar testes diferenciais e validar migrações por comparação de comportamento (p. ex.: equivalência após reescrita ou troca de biblioteca, comparação entre saída antiga e nova, validar migração)."
---

# Testes diferenciais e validação de migrações

## Parte 1 — Leitura e planejamento

1. Leia os contratos, os testes e os pontos de entrada das duas implementações. Identifique a versão de referência, a candidata e as diferenças planejadas. Use a especificação do projeto para decidir qual comportamento deve prevalecer em caso de divergência.
2. Selecione entradas representativas, casos de fronteira, erros e, quando pertinente, sequências de operações. Defina como inicializar estados equivalentes e quais saídas, mudanças de estado e efeitos observáveis devem ser comparados.
3. Documente normalizações justificadas para valores variáveis, como identificadores gerados e horários. Defina tolerâncias para diferenças esperadas de precisão, formato ou ordenação. Preserve diferenças que alterem significados ou contratos.
4. Planeje a execução isolada e os critérios de aceite. Para migrações entre serviços, inclua estados iniciais, dependências externas e indicadores para decidir avanço ou reversão. Em pedidos de diagnóstico, encerre com o plano e as evidências disponíveis.

## Parte 2 — Implementação e testes

1. Para refatorações e trocas de bibliotecas, execute ambas as versões com a mesma entrada por suas interfaces usuais. Use adaptadores estreitos quando os formatos de chamada diferirem e preserve os resultados originais para diagnóstico.
2. Para migrações entre serviços ou stacks, inicialize conjuntos de dados equivalentes em ambientes separados. Use dados sintéticos ou amostras autorizadas e sanitizadas. Capture efeitos como gravações e eventos em destinos isolados, sem duplicar operações em sistemas compartilhados.
3. Compare saídas, erros, estado e efeitos com as regras aprovadas. Controle relógio e aleatoriedade quando necessário. Registre cada divergência com entrada, versões, resultados brutos e normalizados e comando de reprodução.
4. Classifique divergências como mudança esperada, defeito da referência, regressão da candidata ou inconclusiva. Converta casos relevantes em testes de regressão e execute a comparação novamente após os ajustes.
5. Entregue o relatório com amostra, cobertura, divergências e limitações. Para migrações, indique se os critérios de aceite foram atingidos e quais evidências ainda faltam antes da promoção.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao substituir uma biblioteca de datas, execute a implementação antiga e a nova sobre as mesmas entradas, compare os resultados e investigue cada divergência antes de remover a antiga.

## Skills relacionadas

- [property-based-testing](../property-based-testing/SKILL.md) para gerar entradas e sequências de operações.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para verificar compatibilidade dos contratos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
