---
name: incremental-legacy-modernization
description: "Use when modularizing a legacy monolith or extracting a service incrementally while preserving contracts, data ownership, and rollback (e.g. replace a legacy system gradually, no big-bang rewrite, strangler pattern, extract a service from a monolith). Use ao modernizar sistemas legados por modularização ou extração de microsserviços (p. ex.: substituir sistema legado aos poucos, sem reescrever tudo, padrão strangler, extrair serviço do monólito)."
---

# Modernização incremental e extração de microsserviços

## Parte 1 — Leitura e diagnóstico

1. Defina se o objetivo pede modularização interna, extração ou uma sequência entre as duas. Registre a referência de comportamento, latência, erros e consistência e os critérios de sucesso, como independência de deploy, escala ou isolamento de falhas. Confirme o limite do domínio, o responsável pelo novo serviço e a capacidade de operá-lo. Use `architecture-tradeoff-analysis` se a topologia ainda estiver em decisão.
2. Inventarie entradas, consumidores, relatórios, tarefas agendadas, escritas diretas e efeitos externos. Mapeie invariantes transacionais. Preserve junto o que exige a mesma fronteira atômica ou desenhe um fluxo distribuído com estados intermediários e compensações explícitas. Use `distributed-transactions-and-sagas` quando aplicável.
3. Escolha um fluxo e delimite a unidade de migração, como organização, partição ou conjunto de operações. Defina o proprietário das escritas em cada etapa, os contratos compatíveis, os limites de atraso e divergência e quando pausar. Planeje a transferência e o retorno da propriedade dos dados separadamente da mudança de tráfego. Em modo somente leitura, entregue o plano sem modificar código ou dados.

## Parte 2 — Implementação e validação

Execute testes de caracterização pelo ponto de entrada real. Na modularização interna, introduza uma interface estável, mova as responsabilidades e migre os consumidores por fluxo. Confira direção das dependências, compatibilidade e transações. Use `modular-monolith-design` para detalhar essa etapa. Quando o fluxo for extraído para outro processo, siga também os passos abaixo.

1. Introduza uma interface no ponto de entrada e um adaptador para o serviço novo. Preserve os contratos usados pelos consumidores. Estabeleça autenticação entre componentes, autorização do recurso, timeouts, identificadores de operação e observabilidade. Em comparação paralela, execute apenas leituras ou suprima os efeitos externos no caminho candidato.
2. Carregue os dados e sincronize alterações a partir da fonte oficial, usando um ponto de partida consistente. Preserve versões, exclusões e permissões. Valide a cobertura e a integridade com reconciliação por partição, acompanhando atraso e divergência. Mantenha o destino sem autoridade de escrita até a transferência.
3. No corte autorizado, interrompa a admissão no caminho antigo e drene ou concilie operações em andamento. Bloqueie no ponto de escrita os clientes antigos, inclusive workers e tarefas reservadas. Quando houver troca concorrente de autoridade, valide o identificador monotônico do escritor na transação de escrita. Confirme que a sincronização consumiu as alterações até o marco final da origem e que as invariantes estão preservadas. Só então habilite o novo escritor e direcione a ele os consumidores migrados.
4. Antes da primeira escrita no destino, ensaie a reversão. Se houver escritas após o corte, para devolver a autoridade à origem, suspenda novas escritas no destino, concilie e replique as alterações aceitas de forma idempotente, evitando que a replicação de retorno gere novos eventos em ciclo. Confirme a integridade antes de mudar o roteamento. Se a origem não puder receber o estado com segurança, mantenha a autoridade no destino ou o fluxo pausado até a recuperação. Nunca encaminhe uma nova tentativa de efeito externo sem conciliar o resultado anterior.
5. Teste contratos pelos pontos de entrada reais e simule atraso, eventos fora de ordem, duplicação, falha parcial, worker antigo reiniciado, divergência e reversão após escritas novas. Monitore por partição antes de ampliar. Desative rotas, acessos e replicação antigos somente depois de verificar consumidores remanescentes e encerrar a janela de reversão autorizada.

Entregue o mapa de dependências, o plano de migração, o controle de propriedade dos dados, os resultados dos testes e as condições para a próxima etapa.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para extrair o módulo de faturamento de um monólito, defina o contrato e a posse dos dados, rode o novo serviço em paralelo, migre o tráfego por etapas e mantenha o caminho de reversão.

## Skills relacionadas

- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) para comparar fluxos.
- [progressive-delivery](../progressive-delivery/SKILL.md) para ampliar a exposição gradualmente.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) para priorizar o que pagar antes de modernizar.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
