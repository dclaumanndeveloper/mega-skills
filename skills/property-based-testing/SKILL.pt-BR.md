---
name: property-based-testing
description: "Use when testing business invariants with generated inputs or modeling stateful operation sequences. Use ao implementar testes baseados em propriedades para regras de negócio e fluxos com estado."
---

# Testes baseados em propriedades

## Parte 1 — Leitura e planejamento

1. Leia os contratos, as regras de negócio e os testes atuais. Identifique propriedades observáveis, como preservação de registros em uma conversão, idempotência e conservação de saldo em uma transferência sem taxas.
2. Defina domínios válidos e inválidos, casos de fronteira e resultados esperados. Use especificações, relações entre operações ou modelos de referência independentes para definir as asserções.
3. Para fluxos com estado, mapeie o estado inicial, as operações, suas pré-condições e transições. Defina quais invariantes devem valer após cada passo e quais rejeições precisam preservar o estado.
4. Escolha uma ferramenta compatível com o runner, como Hypothesis ou fast-check. Defina como reproduzir e minimizar falhas e quanto tempo a suíte pode consumir no CI. Em pedidos de diagnóstico, entregue o mapa de propriedades e o plano antes de alterar a suíte.

## Parte 2 — Implementação e testes

1. Para funções e regras de negócio, crie geradores que representem o domínio e alcancem valores de fronteira. Gere casos inválidos separadamente quando a rejeição fizer parte do contrato. Verifique o comportamento por meio das interfaces usuais do projeto.
2. Para fluxos com estado, gere sequências de operações e execute cada sequência desde um estado isolado. Compare os resultados e o estado observável ao modelo de referência ou às invariantes, inclusive após operações rejeitadas.
3. Permita que a ferramenta reduza entradas e sequências que falham. Registre o contraexemplo mínimo observado, a seed ou o caminho de reprodução conforme a ferramenta, a versão e o comando usado. Preserve exemplos relevantes como regressões quando necessário.
4. Execute os testes de exemplo existentes e a nova suíte. Configure limites de casos, tempo e comprimento de sequências no CI. Valide que contraexemplos conhecidos continuam reproduzíveis e registre os cenários fora do escopo.
5. Entregue as propriedades cobertas, os geradores, as evidências dos testes e as instruções para reproduzir e investigar falhas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma função que converte moedas, defina propriedades como "converter e voltar preserva o valor dentro da tolerância" e "o total de uma lista não depende da ordem", gere entradas com valores de fronteira, deixe a ferramenta reduzir uma falha ao menor caso e salve esse caso como teste de regressão.

## Skills relacionadas

- [automated-regression-testing](../automated-regression-testing/SKILL.md) para integrar as verificações à suíte de regressão.
- [mutation-testing-and-assertion-quality](../mutation-testing-and-assertion-quality/SKILL.md) para avaliar a capacidade de detecção das asserções.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
