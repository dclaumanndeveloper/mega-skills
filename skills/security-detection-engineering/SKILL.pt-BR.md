---
name: security-detection-engineering
description: "Use when designing, testing, or tuning defensive security detections from audit telemetry. Use para criar, validar e ajustar regras defensivas de detecção a partir de eventos de segurança e auditoria."
---

# Engenharia de detecções de segurança

## Parte 1 — Leitura e diagnóstico

1. Defina a condição que a equipe precisa investigar, o ambiente coberto, o responsável e a ação de triagem. Por exemplo, investigue uma concessão de privilégio administrativo sem mudança aprovada vinculada.
2. Mapeie fontes e campos necessários, como ator, alvo, resultado, locatário e horário. Verifique cobertura, atraso de ingestão, esquema e qualidade dos identificadores. Diferencie ausência de evidência de ausência de ocorrência.
3. Identifique operações legítimas semelhantes. Defina como correlacionar aprovações e exceções, com escopo, responsável e validade. Combine critérios de aceitação para atraso, duplicação, volume e falsos positivos.

Em **modo somente leitura**, entregue a matriz `hipótese | telemetria | lógica esperada | lacunas | testes`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Versione a regra no mecanismo disponível, com identificador estável, dependências de esquema, janela, chave de agrupamento, severidade, responsável e procedimento de triagem. Correlacione eventos no escopo correto de conta ou locatário. Inclua no alerta apenas o contexto necessário e referências às evidências com acesso controlado.
2. Use eventos sintéticos para testar casos que devem disparar, casos legítimos semelhantes e exceções expiradas. Cubra limites da janela, duplicatas, eventos fora de ordem, atraso e campos ausentes. Verifique se lacunas de ingestão ou mudanças de esquema geram um sinal separado de saúde da coleta.
3. Verifique a quantidade esperada de alertas, a correlação com os eventos e o encaminhamento usando um destino de teste. Separe horário do evento, ingestão e detecção para medir atraso. Confirme que tentativas repetidas não geram alertas duplicados para a mesma ocorrência.
4. Avalie a regra sem notificações operacionais em homologação ou com replay autorizado de eventos sanitizados. Compare resultados e atraso com os critérios definidos. Calcule métricas de acerto apenas sobre exemplos com classificação conhecida e registre as lacunas da amostra. Ajuste condições e exceções com base na revisão dos resultados.
5. Ative notificações gradualmente após validar a regra e o procedimento de triagem. Monitore volume, atraso e saúde das fontes, defina condições de reversão e use os testes de regressão a cada mudança de regra ou esquema.

## Entrega

Entregue regras, fixtures sintéticas, resultados dos testes, métricas observadas, cobertura e procedimento de implantação e reversão. Registre fontes ausentes e cenários ainda não validados.

Consulte `../security-audit-logging/SKILL.md` para produzir evidências e `../incident-monitoring-setup/SKILL.md` para roteamento de alertas. Use `../threat-hunting-and-attack-coverage/SKILL.md` para procurar atividade que as regras ainda não detectam.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para detectar uma concessão de privilégio administrativo sem mudança aprovada vinculada, mapeie os campos de ator e alvo, correlacione com os pedidos de mudança, teste com eventos reais e simulados, meça falsos positivos por duas semanas e documente a triagem de cada alerta.

Em instalação parcial, use a coleta e o roteamento equivalentes do projeto.
