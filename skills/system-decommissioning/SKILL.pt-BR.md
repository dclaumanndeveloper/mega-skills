---
name: system-decommissioning
description: "Use when retiring an entire application, service, or platform after migration or end of life. Use ao desativar um sistema legado e verificar dependências, retenção e baixa dos recursos."
---

# Desativação segura de sistemas legados

## Parte 1 — Leitura e diagnóstico

1. Identifique o responsável pelo sistema, a data de corte e o escopo da retirada. Inventarie tráfego, consumidores externos, tarefas periódicas, filas, contas de serviço, credenciais, DNS, monitoramento e infraestrutura. Marque recursos compartilhados e confirme seus responsáveis.
2. Cruze telemetria com configurações, agendadores e evidências dos responsáveis. Use uma janela que cubra ciclos relevantes, como fechamento mensal, ou ensaie a execução de dependências raras. Ausência de tráfego durante uma janela curta deixa a verificação pendente. Valide o destino substituto e o tratamento do trabalho já iniciado.
3. Identifique dados, cópias e registros sujeitos a retenção ou guarda obrigatória. Defina responsável, acesso, prazo e recuperação após encerrar o sistema. Inclua chaves de descriptografia, formato e ferramentas necessárias para ler o arquivo. Use `data-retention-lifecycle` para aplicar a política.
4. Ordene etapas reversíveis e irreversíveis. Registre as evidências necessárias para encerrar a janela de reversão, o impacto de religar o legado após novas escritas e a autorização aplicável a cada etapa. Em modo somente leitura, entregue o inventário e o parecer por etapa.

## Parte 2 — Implementação e validação

1. Ensaie a retirada. Quando autorizado, interrompa a entrada de novos trabalhos e retire rotas e agendamentos em etapas reversíveis. Drene ou reconcilie filas e tarefas em andamento. Mantenha a observabilidade necessária para detectar tentativas de uso, falhas em consumidores e efeitos tardios.
2. Verifique a nova aplicação, os fluxos raros e a recuperação dos dados retidos. Use `backup-and-recovery` para testar a restauração ou leitura com as permissões e chaves que permanecerão disponíveis. Em caso de dependência recém-descoberta, pause a etapa e retome somente após encaminhar o consumidor ou validar uma reversão compatível com o estado atual.
3. Após confirmar as condições de encerramento da janela de reversão, revise o plano de baixa e o impacto sobre dependências compartilhadas. Com autorização para a operação específica, retire os recursos exclusivos e revogue os acessos obsoletos. Preserve o acesso e as chaves necessários para arquivos retidos. Use `infrastructure-as-code` quando os recursos já forem gerenciados pelo código.
4. Verifique que o legado não recebe novos trabalhos, a operação de destino continua íntegra e os arquivos retidos seguem acessíveis apenas a perfis autorizados. Atualize o catálogo de serviços, a documentação operacional e os alertas. Registre recursos ainda ativos, motivo, responsável e próxima data de revisão.

Entregue o inventário com o estado de cada recurso, as evidências de desligamento, o registro de retenção e recuperação e as pendências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para desativar um sistema legado, confirme que ninguém mais o usa, migre ou arquive os dados pela política de retenção, avise as dependências, desligue em etapas reversíveis e remova os recursos por último.
