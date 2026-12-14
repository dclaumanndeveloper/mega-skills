---
name: distributed-service-configuration
description: "Use when runtime configuration changes must propagate safely across services, workers, and replicas running different versions. Use ao projetar configuração distribuída e validar a coexistência de versões."
---

# Configuração distribuída de serviços

## Parte 1 — Leitura e diagnóstico

1. Mapeie a fonte oficial, os responsáveis, os consumidores e a precedência entre valores padrão, ambiente e substituições locais. Identifique o que só é lido na inicialização e o que muda em execução. Registre escopo por ambiente ou cliente, valores obrigatórios e dependências entre chaves. Use `secrets-and-credential-management` para os valores secretos e distribua referências conforme a política do projeto.
2. Versione o esquema e as revisões de configuração separadamente. Monte uma matriz entre versões de APIs e workers e as revisões que podem consumir. Inclua mensagens enfileiradas, operações em andamento e réplicas temporariamente desconectadas. Defina quais combinações mistas são válidas e quais exigem compatibilidade intermediária, mudança em fases ou pausa do fluxo.
3. Defina a janela de propagação, o critério de avanço e o comportamento por classe de configuração quando a fonte estiver indisponível. Para uma configuração crítica de segurança cuja validade não possa ser confirmada, bloqueie a operação afetada conforme a política. Em modo somente leitura, entregue o inventário, a matriz e o plano.

## Parte 2 — Implementação e validação

1. Reutilize o mecanismo de configuração do projeto. Valide tipos, intervalos e regras entre chaves antes de distribuir, e novamente no consumidor antes de aplicar. Agrupe os valores que precisam mudar juntos em uma revisão imutável, aplicada atomicamente por consumidor. Registre qual revisão foi desejada, recebida, aplicada ou rejeitada, sem expor valores sensíveis.
2. Distribua em etapas autorizadas e verifique a revisão efetiva nas instâncias elegíveis, inclusive workers e réplicas novas. Enquanto coexistirem versões, mantenha as combinações validadas. Para fluxos que exigem a mesma semântica nas duas pontas, vincule cada operação a uma revisão compatível e carregue essa versão no contrato ou introduza uma fase compatível antes de ativar a mudança. Se a propagação exceder a janela ou houver rejeições, pause o avanço e identifique as instâncias divergentes.
3. Reaplique uma versão válida e compatível como nova revisão, impedindo que atualizações atrasadas sobrescrevam a decisão. Confira se tarefas enfileiradas e dados gerados ainda podem ser processados após a reversão. Quando a revisão anterior for incompatível com efeitos já produzidos, mantenha o fluxo afetado pausado e concilie seus efeitos antes de retomar.
4. Teste com versões mistas de API e worker, configuração inválida, fonte indisponível, entrega fora de ordem, reinício durante a mudança e reversão após uso da nova configuração. Verifique tanto a revisão efetiva quanto o comportamento pelos pontos de entrada reais.

Entregue o esquema, a matriz de compatibilidade, a política de distribuição e reversão e as evidências dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao alterar um limite de configuração usado por vários serviços, publique primeiro uma versão que aceite o formato antigo e o novo, valide a propagação entre réplicas e só depois remova o formato antigo.
