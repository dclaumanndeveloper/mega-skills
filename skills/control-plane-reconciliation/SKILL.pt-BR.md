---
name: control-plane-reconciliation
description: "Use when a control plane must provision and manage resources asynchronously from declared desired state (e.g. reconciliation loop, controller or operator, desired state and actual state, converge to declared configuration). Use ao projetar provisionamento declarativo e reconciliação do ciclo de vida de recursos (p. ex.: laço de reconciliação, controlador ou operador, estado desejado e estado real, convergir para a configuração declarada)."
---

# Arquitetura de plano de controle para provisionamento

## Parte 1 — Leitura e diagnóstico

1. Identifique recursos gerenciados, seus responsáveis e as operações permitidas de criação, atualização e remoção. Mapeie quem declara o estado desejado, de onde vem o estado observado e quais partes do serviço devem continuar funcionando quando o plano de controle estiver indisponível.
2. Defina identidade estável, geração do estado desejado e estado observado de cada recurso. Distinga pedido aceito de recurso disponível. Especifique como informar a geração efetivamente observada, condições de prontidão, falhas transitórias e impedimentos que exigem intervenção. Registre quais atributos são gerenciados pelo reconciliador e quais podem ser alterados externamente.
3. Mapeie dependências, operações concorrentes e efeitos irreversíveis. Defina a ordem das mudanças, como confirmar a geração vigente e o que fazer com recursos parcialmente criados. Para remoção, defina autorização, propriedade, dependentes e retenção. Em modo somente leitura, entregue o mapa, os contratos e os cenários de teste.

## Parte 2 — Implementação e validação

1. Persista o estado desejado antes de iniciar efeitos. Permita consultar o progresso por recurso e geração. Faça cada ciclo ler o estado atual, observar o provedor e aplicar apenas a diferença sob sua responsabilidade. Se forem usadas notificações, mantenha uma reavaliação periódica para detectar alterações ou eventos perdidos.
2. Controle a concorrência por identidade do recurso. Antes do efeito, confira a geração e as permissões vigentes. Use operações condicionais ou controle de versão no destino quando disponíveis. Finalize o status com atualização condicional para que um executor antigo não marque uma geração nova como pronta. Se um efeito antigo já estiver em andamento, confirme seu resultado e reconcilie com a geração vigente antes de iniciar uma operação conflitante.
3. Use referências estáveis para localizar efeitos externos. Após timeout, confirme o resultado no provedor antes de repetir. Mantenha efeitos indeterminados pendentes e use `idempotency-and-reconciliation` para tratar retentativas. Na remoção, confirme identidade e propriedade e preserve o registro de exclusão até encerrar dependências e verificar o resultado. Use `infrastructure-as-code` quando um fluxo de provisionamento já for administrado dessa forma.
4. Teste com recursos descartáveis. Simule criação bem-sucedida com resposta perdida, nova geração durante a execução, alterações externas, dependência indisponível, dois reconciliadores, remoção interrompida e reinício. Confira que a geração vigente converge sem duplicatas e que impedimentos ficam visíveis. Interrompa o plano de controle em teste e verifique o comportamento dos recursos existentes e a retomada do reconciliador.

Entregue o contrato de estado desejado e observado, o fluxo de reconciliação, as regras de concorrência e exclusão e as evidências dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um serviço que cria instâncias de banco sob demanda, grave o estado desejado, deixe um controlador reconciliar o estado real de forma idempotente e teste a recuperação após falha no meio da criação.
