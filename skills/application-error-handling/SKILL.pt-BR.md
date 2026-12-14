---
name: application-error-handling
description: "Use when designing or auditing how an application detects, classifies, propagates, retries, logs, and reports errors to users and callers. Use para projetar ou auditar como uma aplicação detecta, classifica, propaga, repete, registra e comunica erros a usuários e chamadores."
---

# Tratamento de erros em aplicações

Esta skill trata do **desenho do tratamento de erros no código**. A triagem em ferramenta de erros fica em `../sentry-error-monitoring-and-triage/SKILL.md`, a investigação de um bug em `../systematic-bug-diagnosis/SKILL.md` e a observabilidade de serviços em `../microservices-observability/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Levante o que o código faz hoje com falhas: exceções engolidas, capturas genéricas, códigos de erro inconsistentes, mensagens que vazam detalhes internos, retentativas sem limite e logs de erro sem contexto. Identifique as fronteiras onde erros cruzam camadas: entrada, domínio, persistência, serviços externos e filas.
2. Classifique os erros do domínio: entrada inválida, regra de negócio violada, não autorizado, não encontrado, conflito, dependência indisponível e defeito interno. Verifique se cada classe tem tratamento, código de resposta e mensagem adequados e se erros esperados e inesperados são distintos.
3. Avalie a segurança e a privacidade do que é exposto e registrado: rastros de pilha para usuários, dados pessoais e segredos em mensagens e logs, e mensagens que revelam a existência de contas ou de recursos.

Em **modo somente leitura**, entregue a matriz `fronteira | erro | tratamento atual | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Defina uma taxonomia de erros e um formato de resposta consistente, com código estável, mensagem segura para o usuário e identificador de correlação, e converta os erros de baixo nível em erros do domínio nas fronteiras. Preserve a causa original para diagnóstico, sem expô-la ao chamador.
2. Trate cada erro no nível em que há decisão a tomar. Propague os demais, evite capturas vazias e capturas genéricas que escondam defeitos e garanta a liberação de recursos e a consistência do estado em falhas parciais.
3. Separe falhas transitórias de permanentes. Repita apenas operações seguras ou idempotentes, com limite, recuo exponencial e variação aleatória, conforme `../idempotency-and-reconciliation/SKILL.md`, e use tempo limite em chamadas externas. Em falha persistente, degrade o recurso ou interrompa com uma mensagem clara.
4. Registre o erro uma vez, no ponto adequado, com contexto útil (operação, identificadores, versão e correlação) e nível coerente, sem dados sensíveis, e envie defeitos inesperados à ferramenta de erros. Evite alertas para erros esperados do usuário.
5. Teste os caminhos de falha: entrada inválida, dependência fora do ar, timeout, erro no meio de uma operação, retentativa duplicada e formato de resposta. Confirme que nenhuma mensagem vaza detalhes internos, que o estado permanece consistente e que os logs trazem a correlação.

## Entrega

Entregue a taxonomia, o formato de resposta, as regras de propagação e de retentativa, os testes dos caminhos de falha e as mudanças de registro. Registre fronteiras e integrações ainda não revisadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um endpoint que falha com uma exceção genérica, converta o erro do provedor de pagamento em um erro de dependência indisponível, responda com código estável e identificador de correlação, repita só a operação idempotente com recuo e registre a causa original apenas no log.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
