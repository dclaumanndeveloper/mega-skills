---
name: browser-monitoring
description: Use when setting up synthetic browser checks for authorized websites, diagnosing local browser resource usage, or implementing browser monitoring reports and alerts. Use também para monitoramento sintético de sites, diagnóstico de consumo no navegador local e alertas de jornada.
---

# Monitoramento de navegador

Use um fluxo para verificar sites pelo navegador e outro para diagnosticar abas, extensões e processos locais. Entregue um relatório sob demanda, configure monitoramento contínuo ou faça ambos conforme o pedido.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Monitorar sites

- Confirme URLs, ambientes, fluxos autorizados, navegador e condições que indicam sucesso. Use Playwright, Selenium ou o executor sintético já adotado. Use contextos isolados e dados de teste. Para etapas com efeitos externos, use ambiente de teste ou uma operação expressamente autorizada com efeitos controlados. Quando o teste escrever dados, use identificadores de teste e limpeza ou idempotência conforme o ambiente.
- Combine disponibilidade HTTP com verificações de interface. Procure um elemento ou estado funcional após cada etapa crítica. Registre erros JavaScript, requisições falhas relevantes e tempos de navegação e interação. Use condições observáveis de prontidão e timeouts por etapa.
- Registre URL sanitizada, etapa, horário, navegador, duração, mensagem e evidência da falha. Capture screenshot ou trace quando útil e permitido. Remova ou restrinja dados pessoais, cookies, tokens, parâmetros sensíveis, conteúdo de páginas autenticadas e informações de pagamento. Use credenciais de teste sob gestão de segredos.

## 2. Diagnosticar o navegador local

- Identifique navegador, versão, sistema, perfil afetado e sintoma. Use o gerenciador de tarefas do navegador e o monitor do sistema para medir CPU, memória, GPU e rede quando disponíveis. Reproduza a mesma carga por uma janela definida e observe tendência, picos e efeitos após períodos de repouso.
- Correlacione abas, extensões e processos com o sintoma. Compare perfil normal e perfil de teste limpo quando autorizado. Considere processos compartilhados, cache e pressão de memória do sistema antes de atribuir vazamento a uma aba. Preserve abas, sessão e configurações. Confirme autorização para fechar abas ou alterar extensões.
- Para monitoramento local contínuo, prefira métricas agregadas de processo. Colete detalhes por aba ou extensão somente no escopo autorizado e registre limites de acesso da ferramenta.

## 3. Configurar execução contínua

- Use um runner persistente autorizado, como o serviço sintético existente, CI agendado ou tarefa do sistema. Defina frequência, timeout, limites de concorrência e retenção. Para medições locais, documente se o navegador e o computador precisam permanecer ativos.
- Defina alertas com limiar, janela, destino e ação esperada. Agrupe falhas repetidas, sinalize recuperação e trate ausência de execução como indisponibilidade do monitor. Diferencie indisponibilidade HTTP, regressão da jornada e falhas do runner, da rede ou das credenciais.
- Teste uma execução saudável, uma falha controlada e recuperação. Valide a entrega de alertas em canal autorizado. Se faltar runner persistente, entregue a verificação sob demanda e a configuração preparada, indicando que a execução contínua fica pendente.

## 4. Entregar

Informe o que foi verificado, quando, resultados, impacto e limitações, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Para monitor contínuo, informe frequência, último resultado confirmado e estado da configuração e dos alertas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o checkout responde HTTP 200 mas o resumo do pedido nunca aparece, registre a falha funcional nessa etapa e confira erros relevantes. Use uma conta de teste e encerre o fluxo antes da cobrança se a compra não estiver autorizada. Se a memória local cresce ao repetir o fluxo, compare a mesma carga em um perfil de teste e registre os processos envolvidos antes de atribuir a causa.

Consulte [real-user-monitoring](../real-user-monitoring/SKILL.md).

Em instalação parcial, use verificações equivalentes e registre as pendências.
