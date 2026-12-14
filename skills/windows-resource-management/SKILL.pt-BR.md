---
name: windows-resource-management
description: Use when diagnosing Windows resource usage, reporting CPU, memory, disk, or network bottlenecks, or applying measured performance adjustments to Windows and WSL. Use também para diagnosticar consumo de recursos no Windows e WSL e aplicar ajustes reversíveis de desempenho.
---

# Controle de recursos do Windows

Meça o consumo, identifique o gargalo e aplique mudanças reversíveis que atendam à carga de trabalho. Entregue um relatório com o antes, o depois e o impacto observado.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Medir e diagnosticar

- Confirme o sintoma, a carga que o produz, a versão do Windows, o hardware e se o computador é gerenciado. Use o Gerenciador de Tarefas para triagem. Use Monitor de Recursos ou Monitor de Desempenho para correlacionar processos com recursos ao longo do tempo. Se usar PowerShell, descubra os nomes dos contadores disponíveis na instalação, que podem variar com o idioma.
- Registre duração, intervalo de amostragem, carga, eventos de segundo plano e horário. Compare períodos de repouso e de uso representativo. Repita cargas instáveis quando possível.

| Recurso | Evidência a coletar |
| --- | --- |
| CPU | Uso total e por processo, duração dos picos e tempo da tarefa |
| Memória | Memória disponível, comprometida, consumo por processo e atividade de paginação |
| Disco | Espaço livre, latência, atividade, fila e processos com I/O. Correlacione com paginação, sincronização e workloads em segundo plano. |
| Rede | Taxa de transferência por processo ou interface, latência e erros quando disponíveis |
| Inicialização | Aplicativos habilitados, impacto observado e dependências de serviços ou tarefas agendadas |

- Para `vmmemWSL`, use `wsl --list --verbose` para identificar distribuições em execução. Identifique processos e contêineres na distro e compare memória disponível, cache, swap e atividade de disco com as medições do Windows. Exemplos de ferramentas Linux incluem `free -h`, `vmstat` e `ps`. Registre quais fontes sustentam a atribuição do gargalo.

## 2. Aplicar ajustes

- Priorize o processo ou configuração ligado à evidência. Ajuste a carga, concorrência ou agenda pelo aplicativo quando possível. Para inicialização, confirme a função e o impacto antes de desabilitar itens opcionais. Preserve serviços essenciais, controles de segurança e políticas administradas.
- Para WSL 2, avalie limites de memória ou processadores em `%UserProfile%\.wslconfig` conforme a capacidade do host e o mínimo da carga Linux. Preserve as demais opções, registre o valor anterior e considere que o arquivo afeta as distribuições WSL 2 do usuário. Monitore swap, latência e falhas por falta de memória. Consulte [windows-wsl-setup](../windows-wsl-setup/SKILL.md) para diagnóstico da instalação.
- Aplique alterações autorizadas uma de cada vez ou em grupos que precisem mudar juntos. Registre valores anteriores e como revertê-los. Antes de parar serviços, encerrar o WSL ou reiniciar, preserve o trabalho e confirme que a interrupção foi autorizada. Em máquina gerenciada, encaminhe mudanças que dependam de política ou elevação ao administrador se essa autorização estiver indisponível.

## 3. Verificar e relatar

Repita a carga com condições comparáveis. Confira a métrica alvo, o tempo percebido pelo usuário e efeitos em outros recursos. Reverta o ajuste se a carga piorar e a reversão for segura. Informe causa confirmada ou hipótese em aberto, valores antes e depois, alterações, reversão e pendências no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o disco e `vmmemWSL` apresentarem picos ao mesmo tempo, verifique se o disco acompanha paginação do host, swap na distro ou I/O do processo Linux. Se a causa confirmada for concorrência excessiva no build, ajuste primeiro a concorrência do build. Meça novamente o tempo total, a latência de disco e a pressão de memória antes de considerar um limite global do WSL.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
