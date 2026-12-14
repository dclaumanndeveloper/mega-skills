---
name: workflow-automation-and-integrations
description: "Use when automating business or technical workflows across systems with low-code tools (such as n8n, Zapier, or Make) or integration scripts: triggers, data mapping, error handling, retries, credentials, and monitoring. Use para automatizar fluxos de trabalho entre sistemas com ferramentas low-code (como n8n, Zapier ou Make) ou scripts de integração: gatilhos, mapeamento de dados, tratamento de erros, novas tentativas, credenciais e monitoramento."
---

# Automação de fluxos e integrações entre sistemas

Esta skill trata de **conectar sistemas com fluxos automáticos**, muitas vezes sem escrever uma aplicação completa. Jobs agendados dentro de uma aplicação ficam em [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md), webhooks enviados por um produto em [outbound-webhook-architecture](../outbound-webhook-architecture/SKILL.md), scripts de linha de comando em [shell-scripting-and-automation](../shell-scripting-and-automation/SKILL.md), reenvios seguros em [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) e credenciais em [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Descreva o processo atual de ponta a ponta: o gatilho (evento, horário, pedido manual), os sistemas envolvidos, os dados que passam, as decisões e exceções, quem faz cada passo hoje, o volume e o custo de errar. Automatize só o que é estável e frequente; processos mal definidos precisam ser ajustados antes.
2. Escolha a ferramenta pelo requisito: plataforma low-code quando o fluxo é linear e os conectores existem, código quando há lógica complexa, volume alto ou exigência de controle, e sempre confirme limites de execução, custo por operação, hospedagem e retenção de dados.
3. Mapeie os dados de cada sistema: campos, formatos, identificadores, limites de taxa das APIs, paginação, dados pessoais e o que acontece quando o campo chega vazio ou em outro formato.
4. Defina o tratamento de falhas antes de construir: o que acontece se um sistema estiver fora do ar, se a resposta vier incompleta, se o mesmo evento chegar duas vezes ou se o passo 3 falhar depois do passo 2 ter gravado algo.

Em **modo somente leitura**, entregue os achados sobre fluxos de automação existentes no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Construa o fluxo em passos pequenos e nomeados, com um gatilho confiável (webhook com assinatura verificada ou consulta periódica com marca de última leitura) e sem lógica escondida em campos livres.
2. Torne cada passo idempotente: use uma chave única por evento, verifique se o registro já existe antes de criar e permita reexecutar o fluxo sem duplicar efeitos, conforme [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
3. Trate erros de forma explícita: novas tentativas com espera crescente só para falhas transitórias, fila de itens com falha para revisão, alerta para quem pode agir e nunca engolir erros em silêncio. Valide os dados de entrada e rejeite o que não cabe no contrato.
4. Guarde as credenciais no cofre da ferramenta ou em um gerenciador de segredos, com o menor escopo possível, uma conta de serviço por integração e rotação planejada. Não coloque segredos em campos de texto do fluxo nem em exportações compartilhadas.
5. Versione o fluxo (exportação para o repositório, descrição das mudanças), teste em um ambiente separado com dados sintéticos e aponte para sistemas de teste antes de ligar na produção.
6. Monitore: execuções com sucesso e falha, atraso, volume e custo, com alerta de falha e um responsável. Reconcilie periodicamente os resultados entre os sistemas para detectar divergências que as falhas silenciosas escondem.

## Entrega

Entregue o desenho do fluxo com gatilho, mapeamento de dados e tratamento de falhas, a configuração versionada, o plano de credenciais, os testes com dados sintéticos, o monitoramento e alertas e o procedimento de reexecução e de desligamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para criar uma tarefa no rastreador a cada pedido pago, use um webhook com assinatura verificada, uma chave única por pedido para não duplicar, novas tentativas com espera crescente, uma fila de falhas com alerta e uma conferência diária entre pedidos e tarefas.

## Skills relacionadas

- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) para jobs agendados dentro da aplicação.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reenvios e conferência entre sistemas.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) para guardar as credenciais das integrações.
- [chat-bot-and-messaging-app-development](../chat-bot-and-messaging-app-development/SKILL.md) para bots e apps de plataformas de mensagens.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
