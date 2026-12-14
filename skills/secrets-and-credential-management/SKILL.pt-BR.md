---
name: secrets-and-credential-management
description: "Use when auditing secret storage and access, configuring a secret manager, or planning and executing authorized credential and certificate rotation (e.g. leaked API key, store passwords and tokens safely, vault, rotate credentials and certificates). Use também para auditar segredos e permissões, configurar cofre de segredos e rotacionar credenciais ou certificados (p. ex.: chave de API vazada, guardar senhas e tokens com segurança, cofre de segredos, rotacionar credenciais). Use para auditar permissões de acesso a chaves, certificados e credenciais."
---

# Gestão de segredos e credenciais

Audite o uso de segredos e implemente mudanças autorizadas no ambiente escolhido. Registre metadados e evidências sanitizadas ao longo do trabalho.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Inventariar e auditar

- Confirme projeto, ambientes, responsáveis, gerenciador de segredos e identidades da aplicação ou do CI. Identifique referências a tokens, senhas, chaves e certificados no código, deploy, infraestrutura e serviços dependentes.
- Registre tipo, identificador sanitizado, origem, consumidores, escopo, expiração e política de rotação. Use operações de leitura e metadados quando possível. Evite recuperar valores quando eles forem desnecessários. Mantenha valores fora de logs, relatórios, tickets, artefatos e parâmetros de linha de comando.
- Use verificações defensivas com ocultação de valores para detectar possíveis exposições. Revise permissões excessivas, credenciais compartilhadas, segredos expirados e diferenças entre ambientes. Registre evidência sanitizada, impacto, prioridade e responsável.
- Em exposição confirmada ou suspeita, preserve evidências e use [incident-response](../incident-response/SKILL.md). Coordene revogação ou contenção imediata conforme o risco e a autorização. Trate a remoção de valores do Git como trabalho próprio, pois cópias e histórico podem persistir.

## 2. Configurar armazenamento e acesso

- Reutilize o serviço aprovado pelo projeto, como o armazenamento protegido do CI, Vault ou o gerenciador do provedor de nuvem. Separe ambientes e conceda a cada consumidor o acesso mínimo. Prefira identidade de workload e credenciais temporárias quando suportadas.
- Versione referências e políticas. Injete valores pelo mecanismo protegido do ambiente. Preserve a disponibilidade ao migrar consumidores e teste falhas de acesso em ambiente apropriado. Proteja também os estados e planos das ferramentas de infraestrutura.
- Para certificados, verifique cadeia, nomes, validade, renovação e pontos de terminação. Preserve a chave privada e confirme o certificado apresentado pelos endpoints que devem recebê-lo.

## 3. Executar rotação autorizada

1. Confirme a credencial, ambiente, consumidores, janela, estratégia de recuperação e autorização. Verifique se o provedor permite versões simultâneas. Sem sobreposição, planeje a troca coordenada e confirme a interrupção esperada.
2. Em rotação planejada com sobreposição, crie a nova versão no meio protegido, atualize os consumidores em etapas e teste autenticação e operações representativas. Inclua jobs agendados, réplicas e caminhos de failover quando aplicável.
3. Verifique a migração dos consumidores antes de revogar a versão anterior. Se a validação falhar, interrompa a troca e use o mecanismo de recuperação planejado. Em caso de comprometimento, use uma credencial segura conforme a resposta ao incidente.
4. Depois da revogação, confira a operação dos consumidores e o estado da credencial no provedor. Registre a próxima renovação ou configure alertas de vencimento quando solicitado.

## 4. Entregar

Inclua escopo, inventário sanitizado, achados priorizados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, mudanças realizadas, verificações por consumidor e pendências. Informe se a credencial anterior continua ativa e por qual motivo, quando aplicável. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para migrar um token usado no deploy e em um job noturno, cadastre a nova versão no armazenamento protegido. Atualize e valide ambos os consumidores, incluindo a execução representativa do job, antes de revogar o token anterior em uma rotação planejada.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
