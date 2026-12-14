---
name: backup-and-recovery
description: Use when configuring automatic backups for databases or Docker volumes, testing restores, measuring recovery objectives, or carrying out an authorized production recovery. Use também para auditar ou configurar backups, testar restauração, medir RTO/RPO e conduzir recuperação de dados.
---

# Backup e recuperação

Detecte os dados que precisam ser protegidos, automatize cópias, teste a recuperação e use evidências da restauração para decidir se os objetivos foram atendidos.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Inventariar dados e dependências

- Identifique ambiente, banco, versão, volumes nomeados, bind mounts e armazenamento externo. Localize a fonte de verdade, configurações, chaves e dependências necessárias para reconstruir o serviço. Registre os responsáveis e objetivos de tempo de recuperação (RTO) e perda aceitável de dados (RPO).
- Escolha um método consistente com a carga. Use ferramentas nativas para bancos ativos. Para volumes, coordene snapshots ou uma pausa de escrita quando necessária. Se banco e arquivos precisarem corresponder, defina um ponto de recuperação coerente entre eles.
- Quando recuperação em um instante específico for necessária, configure a cadeia de backups e logs transacionais suportada pelo banco. Verifique continuidade, retenção e compatibilidade de versões.

## 2. Automatizar os backups

- Use um executor persistente e autorizado. Configure frequência, retenção, verificação de integridade, criptografia e acesso mínimo. Mantenha uma cópia em domínio de falha separado, com proteção contra alterações ou exclusões (cópias imutáveis ou desconectadas, com credenciais de backup separadas das de produção, para resistir a ransomware e a contas comprometidas) quando disponível. Garanta acesso às chaves durante a recuperação.
- Registre origem, ambiente, ferramenta e versão, intervalo coberto, checksum, armazenamento e estado. Monitore falhas, idade da última cópia válida e lacunas nos logs. Verifique a política de retenção antes de excluir cópias.
- Execute e verifique ao menos uma cópia quando houver acesso. Se o executor persistente estiver indisponível, entregue a configuração e informe que o agendamento permanece pendente.

## 3. Testar restauração

- Selecione uma cópia e restaure em ambiente isolado com versão compatível e armazenamento separado. Use rede e credenciais de teste. Contenha tarefas que possam enviar notificações ou gravar em sistemas compartilhados.
- Valide integridade, abertura do banco, tabelas ou arquivos representativos, permissões e um fluxo crítico da aplicação. Para recuperação pontual, confirme que o estado anterior ao instante escolhido está presente e que alterações posteriores ficaram fora.
- Meça o tempo desde o início da recuperação até o serviço passar pelas verificações. Registre o último ponto de dados recuperado e a perda observada em relação ao incidente simulado. Compare os resultados com RTO e RPO. Agende testes recorrentes conforme a política do projeto.

## 4. Conduzir recuperação real autorizada

- Confirme com o responsável o ambiente, os dados, o ponto de recuperação, a interrupção esperada e o plano de retorno antes da troca de tráfego ou substituição de dados. Preserve o estado atual quando possível. Suspenda escritas e consumidores conforme o plano para evitar divergências.
- Prefira restaurar em destino paralelo. Confira a origem do backup, integridade e chave. Verifique os dados, a aplicação e jobs dependentes antes de redirecionar tráfego. Quando houver escritas posteriores ao corte escolhido, use o procedimento autorizado para reconciliá-las. Se a validação falhar, mantenha o incidente aberto e siga o plano de retorno.
- Após o corte, verifique o fluxo crítico, monitore erros e retome consumidores e tarefas na ordem definida. Registre perda observada, duração, evidências, pendências e versão efetivamente restaurada, reportando achados e lacunas no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Entrega

Entregue o inventário protegido, a política de retenção, a automação configurada, o resultado do teste de restauração com tempos medidos e as lacunas que permanecem abertas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma migration afetar o banco e os uploads estiverem em um volume Docker, restaure primeiro em um banco e volume isolados de um ponto coerente. Valide um registro com seu arquivo associado. Só redirecione o tráfego após validar o estado restaurado e confirmar a autorização para a troca.

## Skills relacionadas

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) para o plano de continuidade e os objetivos por serviço.
- [ransomware-readiness-and-response](../ransomware-readiness-and-response/SKILL.md) para backups imutáveis e restauração após ransomware.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
