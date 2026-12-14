---
name: migration-risk-classification
description: "Use when a database, application, infrastructure, or mixed migration needs classification before implementation or cutover. Use ao classificar migrações por tipo, impacto, risco e capacidade de reversão."
---

# Classificação de risco de migrações

## Parte 1 — Leitura e diagnóstico

1. Inventarie as mudanças e a ordem das dependências. Para banco, classifique cada passo como alteração de esquema, transformação ou preenchimento de dados, ou transferência entre instâncias. Para aplicações, identifique mudanças de contrato, execução ou estado persistido. Para infraestrutura, identifique provisionamento, alteração no local, substituição ou retirada de recursos. Uma migração pode combinar os três escopos.
2. Inspecione os artefatos disponíveis, como DDL, plano de infraestrutura, contratos e versões em execução. Registre por mudança o alcance, as dependências vivas, a compatibilidade durante a coexistência, o efeito observável e as evidências disponíveis. Verifique bloqueios e volume no banco, workers antigos e clientes na aplicação e substituições de recursos, conectividade e estado na infraestrutura.
3. Avalie a perda aceitável de dados e o tempo de recuperação, quando aplicáveis. Diferencie reconduzir o tráfego, restaurar dados, reconciliar escritas já aceitas e corrigir na versão nova. Identifique passos irreversíveis e fatos ainda desconhecidos. Em modo somente leitura, produza o parecer a partir das evidências disponíveis.

## Parte 2 — Implementação e validação do parecer

1. Monte uma linha por passo com tipo, risco, impacto, evidência, dependências, reversibilidade, responsável e condição de avanço. Classifique como **baixo** quando o impacto for limitado e a reversão estiver demonstrada, **moderado** quando houver dependências ou impacto controlável que exijam mitigação, **alto** quando puder haver perda de dados, incompatibilidade, interrupção relevante ou recuperação difícil, e **indeterminado** quando faltarem evidências para classificar. Registre impedimentos confirmados mesmo quando houver outras lacunas.
2. Classifique a migração como um todo pelo risco mais grave conhecido e pela interação entre os passos. Não reduza o risco por média. Registre prontidão separadamente. Um passo incompatível com um consumidor ativo fica bloqueado. Evidência obrigatória ausente deixa o parecer pendente enquanto não houver bloqueio confirmado.
3. Indique a estratégia conforme o parecer, como deploy normal, expansão e contração em etapas, migração gradual ou janela de manutenção. Valide as hipóteses com planos e ensaios autorizados, incluindo coexistência, falha parcial e recuperação após novas escritas. Registre o risco residual, os critérios de interrupção e as condições para reclassificar. Encaminhe esquema para `zero-downtime-schema-migrations`, transferência de dados para `database-migration`, modernização de aplicações para `incremental-legacy-modernization` e provisionamento para `infrastructure-as-code`. A classificação orienta o plano e não autoriza a execução.
4. Exemplo de migração mista. Se a remoção de uma coluna ainda usada por um worker coincidir com a substituição de um recurso de infraestrutura, classifique a remoção como alto risco e bloqueie esse passo até retirar o consumidor. Mantenha como pendente a evidência de recuperação do recurso até o ensaio. Reavalie após dividir a migração em passos e verificar a compatibilidade.

Entregue a matriz, o parecer de prontidão, a ordem das etapas, as evidências e os próximos testes. Use `release-readiness-review` para aplicar o parecer à decisão de release.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma migração que remove uma coluna e preenche outra, classifique a remoção como irreversível enquanto houver leitores da versão antiga, o preenchimento como reversível, e a troca de tráfego como reversível por roteamento. Recomende expandir, migrar e só depois contrair, com ponto de decisão antes de cada fase.
