---
name: secure-redundant-apis
description: Use when building a secure highly available API or hardening an existing API across application replicas, databases, queues, and failover paths, or controlling retry budgets and cascading failures. Use também para implementar ou reforçar APIs seguras com redundância entre réplicas, banco, filas e failover, controlar retentativas e prevenir falhas em cascata.
---

# APIs seguras e redundantes

Implemente resiliência sem enfraquecer os controles de segurança. Use [post-quantum-api-security](../post-quantum-api-security/SKILL.md) para autenticação, autorização, segurança de transporte, gestão de chaves e avaliação pós-quântica.

## 1. Definir objetivos e escopo

- Detecte a stack e mapeie balanceador, réplicas, banco, filas, cache, identidade, DNS, segredos e demais dependências críticas. Identifique onde uma falha única afeta múltiplas réplicas.
- Use os objetivos de disponibilidade, recuperação (RTO) e perda aceitável de dados (RPO) para escolher zonas, regiões e estratégia de replicação. Registre pressupostos quando os objetivos estiverem em aberto. Defina impedimentos para escrita e quais operações podem degradar para leitura.
- Siga uma requisição pelos clientes, SDKs, [gateway](../api-gateway-and-edge-routing/SKILL.md), [service mesh](../service-mesh-architecture/SKILL.md) e serviços. Registre por salto os prazos, retentativas implícitas, circuit breakers e chamadas que continuam após o cancelamento.
- Calcule o pior caso por caminho multiplicando as tentativas totais de cada camada, incluindo a primeira. Cinco camadas com três tentativas cada podem gerar até 243 chamadas ao destino se todas repetirem a cadeia inteira. Some caminhos paralelos e compare com traces e capacidade disponível.

Em **modo somente leitura**, entregue o mapa de chamadas e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar configurações nem injetar falhas. Para auditoria completa, siga a entrega da seção 3.

## 2. Implementar redundância por camada

Para APIs novas, implemente o fluxo principal com o contrato e os mecanismos de recuperação desde o início. Para APIs existentes, preserve os contratos utilizados pelos consumidores, introduza mudanças em etapas e defina critérios de reversão.

| Camada | Implementação |
| --- | --- |
| API e balanceador | Execute réplicas em domínios de falha compatíveis com o objetivo. Mantenha estado necessário em armazenamento compartilhado apropriado. Separe prontidão de vivacidade, retire réplicas indisponíveis da rotação e permita que conexões em andamento terminem durante atualização. |
| Banco | Use replicação e failover suportados. Isole o antigo primário antes de aceitar escritas no novo, conforme o mecanismo da plataforma. Considere atraso de replicação e consistência exigida em leituras críticas. Mantenha backups e teste restauração. |
| Fila | Configure redundância e durabilidade conforme os requisitos. Confirme a mensagem após persistir o resultado. Use identificadores estáveis e deduplicação persistente no consumidor. Use outbox transacional ou mecanismo equivalente quando uma gravação e sua publicação precisarem permanecer consistentes. |
| Dependências de segurança | Verifique identidade, distribuição de chaves e segredos, políticas de rede e certificados nas rotas principal e alternativa. Mantenha autenticação e autorização durante degradação. Se a decisão de acesso não puder ser validada, recuse a operação protegida. |

- Aplique timeouts, limites de concorrência e tentativas limitadas para falhas transitórias. Para mutações repetíveis, vincule a chave de idempotência ao cliente ou tenant, à operação e ao conteúdo da solicitação. Persista o resultado e o efeito local de forma atômica quando possível. Se um timeout deixar o resultado de um commit ou efeito externo indeterminado, reconcilie o estado antes de repetir.
- Onde houver suporte e requisito, configure o perfil pós-quântico conforme a skill de referência. Confirme a negociação em cada trecho e também no caminho de failover. Se o perfil for obrigatório, recuse conexões incompatíveis.

### Orçamento de retentativas e prevenção de falhas em cascata

1. Escolha uma camada responsável pela repetição de cada operação e desative repetições sobrepostas. Defina um teto por requisição e um orçamento agregado por dependência e janela. Por exemplo, com limite de 5% sobre 1.000 chamadas iniciais, permita até 50 tentativas extras no conjunto das réplicas. Compartilhe ou distribua essa cota sem multiplicá-la ao escalar. Retentativas não geram novos créditos.
2. Propague o prazo restante e o cancelamento. Desconte espera em filas, conexão e tempo reservado à resposta. Interrompa esperas e tarefas canceláveis ao expirar o prazo. Preserve trabalho durável já aceito e reconcilie efeitos incertos.
3. Para erros transitórios em operações seguras de repetir, use espera exponencial limitada com variação aleatória (jitter). Respeite Retry-After válido como espera mínima. Desista se espera e próxima tentativa não couberem no prazo ou se a cota acabar.
4. Coordene os circuit breakers por dependência. Defina amostra mínima, limiar de falhas, tempo de abertura e limite agregado de sondagens na recuperação. Não repita recusas de circuito aberto. Retome o tráfego gradualmente após sondagens bem-sucedidas e reabra em caso de nova falha.

## 3. Verificar e entregar

- Com [testes de resiliência](../service-resilience-testing/SKILL.md) em ambiente isolado, simule lentidão, falhas transitórias simultâneas, cancelamento e recuperação com várias réplicas. Compare tentativas por chamada inicial, p99, saturação e trabalho após cancelamento com a linha de base. Verifique o teto agregado, ausência de efeitos duplicados e retomada sem pico de chamadas. Entregue a matriz de limites, medições e critérios de reversão.
- Em ambiente de teste, verifique indisponibilidade de réplica, troca de primário, atraso de replicação e reentrega de mensagens conforme a arquitetura. Teste reinício durante uma escrita, solicitação repetida e restauração de backup quando aplicável. Meça o tempo de recuperação e compare a perda de dados observada com o objetivo.
- Verifique autorização, isolamento entre tenants, validade de certificados e negociação TLS durante o failover. Monitore erros, latência, saturação, atraso de réplica e idade da fila sem registrar segredos.
- Entregue código, configuração e instruções para executar, testar e recuperar o serviço. Registre evidências, objetivos medidos, lacunas e dependências do ambiente. Execute testes de falha em ambiente compartilhado somente com autorização para aquele alvo. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a API perder a resposta do banco durante a criação de um pedido, consulte a chave de idempotência no primário autorizado antes de repetir a operação. Caso a transação tenha sido confirmada, retorne o resultado persistido. Publique o evento pelo outbox e confirme o processamento no consumidor após persistir o resultado. Verifique que a rota alternativa mantém as mesmas decisões de acesso.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
