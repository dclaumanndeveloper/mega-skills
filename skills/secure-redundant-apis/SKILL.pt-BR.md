---
name: secure-redundant-apis
description: Use when building a secure highly available API or hardening an existing API across application replicas, databases, queues, and failover paths. Use também para implementar ou reforçar APIs seguras com redundância entre réplicas, banco, filas e failover.
---

# APIs seguras e redundantes

Implemente resiliência sem enfraquecer os controles de segurança. Use [post-quantum-api-security](../post-quantum-api-security/SKILL.md) para autenticação, autorização, segurança de transporte, gestão de chaves e avaliação pós-quântica.

## 1. Definir objetivos e escopo

- Detecte a stack e mapeie balanceador, réplicas, banco, filas, cache, identidade, DNS, segredos e demais dependências críticas. Identifique onde uma falha única afeta múltiplas réplicas.
- Use os objetivos de disponibilidade, recuperação (RTO) e perda aceitável de dados (RPO) para escolher zonas, regiões e estratégia de replicação. Registre pressupostos quando os objetivos estiverem em aberto. Defina impedimentos para escrita e quais operações podem degradar para leitura.
- Para APIs novas, implemente o fluxo principal com o contrato e os mecanismos de recuperação desde o início. Para APIs existentes, preserve os contratos utilizados pelos consumidores, introduza mudanças em etapas e defina critérios de reversão.

## 2. Implementar redundância por camada

| Camada | Implementação |
| --- | --- |
| API e balanceador | Execute réplicas em domínios de falha compatíveis com o objetivo. Mantenha estado necessário em armazenamento compartilhado apropriado. Separe prontidão de vivacidade, retire réplicas indisponíveis da rotação e permita que conexões em andamento terminem durante atualização. |
| Banco | Use replicação e failover suportados. Isole o antigo primário antes de aceitar escritas no novo, conforme o mecanismo da plataforma. Considere atraso de replicação e consistência exigida em leituras críticas. Mantenha backups e teste restauração. |
| Fila | Configure redundância e durabilidade conforme os requisitos. Confirme a mensagem após persistir o resultado. Use identificadores estáveis e deduplicação persistente no consumidor. Use outbox transacional ou mecanismo equivalente quando uma gravação e sua publicação precisarem permanecer consistentes. |
| Dependências de segurança | Verifique identidade, distribuição de chaves e segredos, políticas de rede e certificados nas rotas principal e alternativa. Mantenha autenticação e autorização durante degradação. Se a decisão de acesso não puder ser validada, recuse a operação protegida. |

- Aplique timeouts, limites de concorrência e tentativas limitadas para falhas transitórias. Para mutações repetíveis, vincule a chave de idempotência ao cliente ou tenant, à operação e ao conteúdo da solicitação. Persista o resultado e o efeito local de forma atômica quando possível. Se um timeout deixar o resultado de um commit ou efeito externo indeterminado, reconcilie o estado antes de repetir.
- Onde houver suporte e requisito, configure o perfil pós-quântico conforme a skill de referência. Confirme a negociação em cada trecho e também no caminho de failover. Se o perfil for obrigatório, recuse conexões incompatíveis.

## 3. Verificar e entregar

- Em ambiente de teste, verifique indisponibilidade de réplica, troca de primário, atraso de replicação e reentrega de mensagens conforme a arquitetura. Teste reinício durante uma escrita, solicitação repetida e restauração de backup quando aplicável. Meça o tempo de recuperação e compare a perda de dados observada com o objetivo.
- Verifique autorização, isolamento entre tenants, validade de certificados e negociação TLS durante o failover. Monitore erros, latência, saturação, atraso de réplica e idade da fila sem registrar segredos.
- Entregue código, configuração e instruções para executar, testar e recuperar o serviço. Registre evidências, objetivos medidos, lacunas e dependências do ambiente. Execute testes de falha em ambiente compartilhado somente com autorização para aquele alvo. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a API perder a resposta do banco durante a criação de um pedido, consulte a chave de idempotência no primário autorizado antes de repetir a operação. Caso a transação tenha sido confirmada, retorne o resultado persistido. Publique o evento pelo outbox e confirme o processamento no consumidor após persistir o resultado. Verifique que a rota alternativa mantém as mesmas decisões de acesso.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
