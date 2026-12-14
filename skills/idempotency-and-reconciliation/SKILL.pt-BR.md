---
name: idempotency-and-reconciliation
description: "Use when preventing duplicate effects or reconciling uncertain outcomes in HTTP APIs, webhooks, queues, and workers (e.g. charged twice after a retry, duplicate webhook or message, safe to retry, uncertain outcome after timeout). Use também para revisar ou implementar idempotência, deduplicação e reconciliação em APIs, webhooks e filas (p. ex.: cobrança duplicada após retentativa, webhook ou mensagem duplicada, seguro para repetir, resultado incerto após timeout)."
---

# Idempotência e reconciliação de operações

Identifique efeitos que precisam ocorrer uma única vez por intenção de negócio. Preserve esse requisito durante concorrência, retries, falhas parciais e reentregas.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## Diagnosticar e definir o contrato

- Mapeie a operação, os produtores, os consumidores, os efeitos persistidos e os limites transacionais. Identifique onde um timeout, reinício ou falha de confirmação deixa o resultado incerto.
- Defina a identidade estável da operação, o escopo por cliente e operação, os campos que caracterizam a intenção e o prazo de retenção. Considere a janela de retry, reprocessamento e retenção do provedor. Preserve identificadores e dados sensíveis em logs.
- Defina respostas para nova intenção, repetição concluída, conflito de conteúdo, processamento em curso e resultado indeterminado. Verifique autorização antes de devolver um resultado já persistido.

## Implementar

- Em HTTP, vincule a chave à identidade autorizada, à operação e a uma representação estável dos dados relevantes. Use unicidade ou atualização atômica para reservar a operação sob concorrência. Reutilize o resultado concluído e rejeite a mesma chave com intenção divergente.
- Em webhooks, valide origem e integridade conforme o contrato. Use uma identidade de evento com escopo do emissor e da conta. Persista a recepção ou o efeito antes de confirmar, de acordo com o contrato de entrega. Aplique as regras de ordenação quando eventos atrasados puderem sobrescrever estado recente.
- Em filas, preserve o identificador nas republicações. Confirme a mensagem após persistir o resultado. Quando efeito e deduplicação estiverem no mesmo banco, grave-os na mesma transação. Use outbox quando a gravação precisar publicar um evento e consulte [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) quando aplicável.
- Para efeitos externos, propague a chave quando o provedor oferecer idempotência. Em timeout, consulte o estado pelo identificador da operação antes de repetir. Se o resultado continuar indeterminado, encaminhe para reconciliação. Garanta que uma reserva obsoleta possa ser retomada sem permitir dois executores ativos ou repetir um efeito ainda incerto.

## Testar e entregar

- Use um ambiente autorizado com dados de teste e sandboxes. Teste duplicatas sequenciais e concorrentes, reutilização da chave com dados diferentes, entrega fora de ordem quando relevante e queda depois de persistir o efeito mas antes do ACK ou da resposta. Teste timeout antes e depois de o provedor registrar a operação.
- Verifique quantidade de efeitos, estado final, resposta às repetições e comportamento no vencimento da chave. Registre o procedimento para reconciliar ou encaminhar operações pendentes.
- Entregue diagnóstico, implementação, testes e evidências, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Informe o escopo das garantias, as dependências externas e as verificações pendentes. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um pagamento retornar timeout, mantenha o resultado em aberto e consulte o provedor pelo identificador original. Se a cobrança já estiver confirmada, registre a confirmação local. Reenvie somente quando o contrato e o estado verificado permitirem, mantendo a identidade da operação.

## Skills relacionadas

- [control-plane-reconciliation](../control-plane-reconciliation/SKILL.md) para reconciliar estado desejado e observado em planos de controle.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) para um caso aplicado: confirmação assíncrona e conciliação de Pix e boleto.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
