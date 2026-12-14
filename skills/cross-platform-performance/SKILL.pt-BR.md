---
name: cross-platform-performance
description: "Use when diagnosing or improving machine performance across operating systems, measuring resource bottlenecks, or evaluating hardware upgrades (e.g. slow computer, find the bottleneck in CPU, RAM or disk, is a hardware upgrade worth it, slow VM builds). Use também para diagnosticar desempenho de máquina em diferentes sistemas, medir gargalos e avaliar upgrades (p. ex.: computador lento, achar o gargalo de CPU, memória ou disco, vale trocar o hardware, builds lentos em VM)."
---

# Aprimoramento de desempenho da máquina

Identifique o sistema operacional automaticamente, meça a carga real, aplique ajustes reversíveis e recomende upgrades compatíveis quando houver evidência.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar o ambiente

- Detecte sistema, versão, arquitetura, CPU, memória, armazenamento e GPU quando relevante. Identifique se a sessão roda no host, em VM, contêiner ou WSL. Registre os limites visíveis e quais recursos físicos ficaram fora do alcance.
- Reutilize ferramentas disponíveis e escolha as que correspondem ao sistema detectado. Se o sistema ou a métrica ainda não estiver coberto, consulte a documentação da plataforma e colete somente o que puder verificar.

| Plataforma | Exemplos de ferramentas |
| --- | --- |
| Windows | Gerenciador de Tarefas, Monitor de Recursos, Monitor de Desempenho e PowerShell. Consulte [windows-resource-management](../windows-resource-management/SKILL.md). |
| macOS | Monitor de Atividade, `system_profiler`, `vm_stat` e `iostat`. Consulte ferramentas e sensores suportados pelo modelo. |
| Linux | `lscpu`, `free`, `vmstat`, `iostat`, `ip` e sensores disponíveis. |
| Outros sistemas | Use ferramentas do sistema ou do fornecedor para inventário e telemetria. |

## 2. Medir e explicar o gargalo

- Identifique a tarefa lenta e a métrica que importa, como tempo total, latência ou vazão. Registre carga, dados, concorrência, estado do cache e condição de alimentação. Separe medições com cache frio e quente quando relevante. Repita quando possível e informe a variação.
- Correlacione a métrica alvo com CPU por núcleo, frequência e contenção, pressão de memória e paginação, latência e fila de disco, rede e temperatura quando houver sensores confiáveis. Considere GPU quando ela participa da carga. Em ambientes virtualizados, verifique quotas e tempo de CPU retido pelo hipervisor quando expostos. Registre métricas indisponíveis.
- Confirme uma hipótese com uma comparação controlada quando possível. CPU ocupada, memória preenchida por cache e altos picos transitórios são sinais que precisam de contexto.

## 3. Ajustar e avaliar upgrades

- Priorize ajustes no aplicativo e na carga, como concorrência, cache, disco de trabalho ou tarefas de segundo plano. Aplique mudanças autorizadas e reversíveis em etapas. Preserve valores atuais, dados, políticas do sistema e controles de segurança. Confirme autorização antes de interromper serviços ou reiniciar.
- Recomende RAM quando a carga demonstrar pressão de memória com impacto. Avalie SSD para gargalos de armazenamento e refrigeração quando houver evidência de limitação térmica. Considere capacidade de CPU ou GPU quando o perfil da tarefa indicar ganho.
- Antes de recomendar peças específicas, confirme modelo e documentação do fabricante, compatibilidade, capacidade máxima e possibilidade de substituir ou expandir o componente. Quando só houver acesso à VM, avalie recursos virtuais e indique o que precisa ser medido no host para justificar um upgrade físico.

## 4. Verificar e entregar

Repita a carga em condições comparáveis. Compare métricas de desempenho e efeitos colaterais. Registre alterações e como reverter cada uma. Entregue um relatório com ambiente, causa confirmada ou hipótese, números antes e depois, upgrades priorizados e pendências no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um build em VM ocupa a CPU e o sensor de temperatura está indisponível, compare builds frios e quentes com a mesma concorrência. Verifique quotas de CPU, pressão de memória e paginação. Se a RAM adicional não tiver evidência de benefício, priorize o ajuste que reduziu o tempo medido e registre a ausência de dados térmicos.

## Skills relacionadas

- [home-and-office-network-optimization](../home-and-office-network-optimization/SKILL.md) para diagnosticar a rede local e o Wi-Fi.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
