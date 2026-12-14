---
name: differential-privacy-for-analytics
description: "Use when designing or auditing differentially private aggregate releases with bounded contributions and a shared privacy budget. Use ao planejar, implementar ou revisar divulgações de estatísticas protegidas por privacidade diferencial."
---

# Publicação de estatísticas com privacidade diferencial

## Parte 1 — Leitura e diagnóstico

1. Mapeie estatísticas, públicos, filtros, canais, cadência e divulgações anteriores. Identifique interseções de pessoas entre grupos, períodos, versões do dataset e canais. Inclua tabelas auxiliares e totais que permitam inferir valores por diferença.
2. Defina a unidade protegida, normalmente uma pessoa, e a relação de adjacência, como incluir ou remover todas as suas contribuições. Identifique limites plausíveis de registros, grupos e magnitude por unidade. Verifique o efeito de junções que multiplicam registros.
3. Acorde com os responsáveis o orçamento global de privacidade, seus parâmetros (ε e δ, conforme o mecanismo), o modelo de composição e os critérios de utilidade por métrica. Registre as premissas e as divulgações anteriores sem garantia formal. Se o histórico for incompleto, delimite a garantia à série coberta pela contabilização.
4. Classifique dimensões e categorias como públicas ou derivadas de dados privados. Defina o erro tolerável para contagens, taxas e médias, incluindo grupos raros e denominadores pequenos.

Em **modo somente leitura**, entregue inventário, modelo de ameaça, proposta de orçamento e plano de validação. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Limite as contribuições por unidade após junções e antes da agregação. Use biblioteca consolidada com suporte ao mecanismo, à sensibilidade e ao modelo de adjacência escolhidos. Para taxas e médias, use mecanismo próprio ou combine componentes já protegidos, contabilize ambos e trate denominadores ruidosos pequenos conforme a política.
2. Use categorias fixadas por informação pública ou seleção de partições com privacidade diferencial e orçamento contabilizado. Evite limiares baseados em contagens privadas exatas. Derive totais ou formate resultados por pós-processamento dos agregados protegidos quando aplicável.
3. Controle o orçamento em um registro transacional compartilhado pelos canais. Combine gastos de publicações sobrepostas com um contabilizador compatível com o mecanismo. Use composição paralela apenas quando comprovar que as unidades protegidas são disjuntas. Recuse novas divulgações que excedam o orçamento.
4. Identifique cada divulgação por consulta normalizada, snapshot, configuração do mecanismo e escopo do orçamento. Reserve orçamento de forma atômica, persista um único resultado antes de expô-lo e sirva esse mesmo resultado nas repetições. Após timeout, consulte o registro antes de repetir e mantenha a cobrança se o resultado puder ter saído. Proteja dados brutos, contagens exatas, sementes e estados de aleatoriedade em logs, erros e artefatos.
5. Teste com dados sintéticos e casos esperados de contabilização. Cubra contribuições extremas, junções, coortes sobrepostas, categorias raras ou vazias, recusa por orçamento esgotado e tentativas simultâneas após timeout. Verifique que elas entregam o mesmo artefato sem novo gasto e que falhas antes ou depois da publicação não permitem divulgação sem registro.
6. Meça erro, viés pelo truncamento e utilidade por faixa de tamanho em várias simulações sintéticas. Registre os limites usados e exija que novas métricas e correções com novo resultado passem pela mesma contabilização. Publique somente após validar política, orçamento e autorização do canal.

## Entrega e limites

Entregue configuração versionada, testes, registro de orçamento, modelo de ameaça e relatório de utilidade. Explique quais divulgações e populações a garantia cobre.

Consulte `../analytics-data-access-governance/SKILL.md` para permissões e `../analytics-semantic-layer/SKILL.md` para definições das métricas. Em instalação parcial, use os controles e as definições do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para publicar contagens por região, limite a contribuição de cada pessoa, adicione ruído calibrado ao orçamento de privacidade compartilhado e registre o gasto de cada divulgação para não excedê-lo.
