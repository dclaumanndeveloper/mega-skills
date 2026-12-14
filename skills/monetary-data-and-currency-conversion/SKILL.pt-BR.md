---
name: monetary-data-and-currency-conversion
description: "Use when standardizing money types, exchange rates, rounding, allocations, or reproducible currency conversion across systems. Use para padronizar valores monetários, câmbio, arredondamento, rateios e conversões reproduzíveis entre sistemas."
---

# Valores monetários, câmbio e arredondamento

## Parte 1 — Leitura e diagnóstico

1. Mapeie onde cada valor nasce, é calculado, armazenado, serializado e exibido. Distinga moedas de origem, cobrança, liquidação e relatório. Confirme códigos de moeda, escalas e exceções do provedor por operação. Identifique misturas de moedas, valores sem unidade e campos que usam ponto flutuante.
2. Defina a política por operação. Registre a fonte da cotação, a direção do par, o instante efetivo, a validade e como tratar ausência, expiração, feriados e revisões. Separe a taxa de uma transação da taxa usada para apresentar relatórios.
3. Documente a precisão intermediária, o modo de arredondamento e a etapa em que ele ocorre. Identifique exigências específicas por item, tributo, total ou meio de pagamento. Defina como distribuir resíduos de rateio e qual política se aplica a estornos integrais e parciais.

Em **modo somente leitura**, entregue o inventário e a matriz de políticas com os testes propostos. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Padronize a representação com valor e moeda. Use inteiros em unidades menores ou decimais exatos com escala especificada. Preserve a precisão nas APIs e nos clientes, valide limites e rejeite soma ou comparação direta entre moedas diferentes. Na migração, interprete valores antigos pela unidade comprovada e sinalize os ambíguos.
2. Centralize a conversão conforme a política da operação. Preserve valor e moeda de origem e destino, taxa, direção, fonte, referência ou versão da cotação, instante efetivo e regra de arredondamento. Mantenha casas intermediárias suficientes e arredonde no ponto definido. Quando exigido, calcule e registre cada trecho do câmbio. Trate a ausência de cotação explicitamente e reproduza valores históricos com os dados registrados.
3. Faça rateios na unidade menor aplicável. Distribua o resíduo com regra determinística e desempate por identificador estável. Verifique que as parcelas somam exatamente o total e respeitam os limites das linhas. Para estornos, persista os valores realmente aplicados e use a taxa original, uma nova taxa ou os valores informados pelo provedor conforme o contrato. Defina quem absorve a diferença residual.
4. Em estornos parciais, valide em uma operação atômica o saldo disponível nas moedas limitadas pelo contrato. Reserve o valor enquanto o resultado estiver pendente e repita solicitações com a mesma identidade. Confira o estado no provedor antes de liberar saldo ou reenviar quando o resultado for incerto.
5. Teste moedas com zero e três casas, empates de arredondamento positivos e negativos, limites numéricos, direção invertida de taxa, expiração, cotação ausente, rateio com itens reordenados e estornos simultâneos. Confira que os mesmos insumos reproduzem o mesmo valor e que a soma dos estornos e resíduos respeita os limites contratuais.

## Entrega e limites

Entregue a matriz de políticas, os tipos e contratos atualizados, as mudanças de conversão ou rateio e as evidências dos testes. Registre exceções, decisões pendentes e diferenças de precisão entre sistemas.

Consulte `../financial-ledger-and-audit-trail/SKILL.md` para lançamentos e `../cross-system-data-reconciliation/SKILL.md` para conciliação. Em instalação parcial, use os contratos e procedimentos equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para somar valores em duas moedas, guarde o valor em unidades menores com a moeda, converta com uma taxa registrada com data, defina o arredondamento e teste um rateio que não perca centavos.
