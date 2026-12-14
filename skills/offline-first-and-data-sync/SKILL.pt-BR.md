---
name: offline-first-and-data-sync
description: "Use when adding offline reads, offline edits, or data synchronization to web or installed desktop applications. Use ao planejar, implementar ou testar consulta e edição offline com sincronização em apps web ou desktop instalados."
---

# Aplicações offline e sincronização de dados

## Parte 1 — Leitura e planejamento

1. Leia as rotas, as fontes de dados, os contratos da API, o modelo de sessão e o cache atual. Identifique os navegadores suportados, o que exige uma primeira visita online e quais jornadas devem abrir, consultar ou editar dados sem conexão.
2. Defina, por recurso, quais dados podem ficar no dispositivo, por quanto tempo e como indicar sua última atualização. Documente o comportamento quando o armazenamento estiver indisponível ou cheio, a sessão expirar, o usuário sair ou a conta mudar.
3. Mapeie as operações de escrita, as dependências entre registros e as regras de validação do servidor. Defina como tratar duas edições do mesmo registro, exclusões concorrentes e permissões revogadas durante o período offline. Use resolução explícita quando mesclar automaticamente puder perder dados.
4. Entregue a matriz de jornadas offline, a estratégia de sincronização e os critérios de aceite. Para pedidos de diagnóstico, encerre com o relatório.

## Parte 2 — Implementação e testes

1. Reutilize a infraestrutura da aplicação. Use service worker e cache versionado quando couber para disponibilizar a interface e os recursos estáticos. Use armazenamento local estruturado, como IndexedDB, para dados de consulta. Isole registros por conta, aplique a política de retenção e trate a limpeza de dados na saída ou na troca de conta.
2. Grave a edição local e a operação pendente na mesma transação quando o armazenamento permitir. Use identificadores estáveis de operação, preserve a ordem das alterações dependentes e exiba estados de pendência, confirmação, conflito ou falha. Se a gravação local falhar, informe que a edição continua sem salvar.
3. Retome o envio quando o aplicativo recuperar comunicação, com opção de tentativa manual. Evite depender exclusivamente de sincronização em segundo plano. No servidor, revalide identidade, autorização e dados, aplique idempotência e compare a versão esperada do registro antes de escrever.
4. Preserve alterações pendentes até receber confirmação durável ou resolver uma rejeição. Aplique espera progressiva em falhas transitórias e ofereça resolução explícita para conflitos. Na atualização da aplicação, preserve operações pendentes e teste a migração do armazenamento local.
5. Teste primeira visita sem internet, consulta após visita online, edição offline, fechamento e reabertura, perda de conexão durante envio, repetição sem duplicidade, edição concorrente, exclusão remota, troca de conta e atualização da aplicação com fila pendente.
6. Entregue as alterações, os resultados dos testes e os limites observados por navegador. Documente como identificar operações pendentes e recuperar a sincronização.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um app de anotações que funciona sem conexão, grave as alterações localmente, sincronize quando a rede voltar, defina a regra de conflito e teste a edição simultânea do mesmo item em dois dispositivos.

## Aplicativos desktop instalados

- **Planeje o ciclo de vida.** Determine o que funciona na primeira abertura offline e após a autenticação, quais versões de sistema são suportadas e como o app se comporta ao suspender, retomar, reiniciar, bloquear o perfil e trocar de conta. Defina quando a fila pode ser retida ou deve ser limpa e como avisar sobre edições ainda não recebidas pelo servidor.
- **Persista e retome.** Em um banco embarcado por conta, como SQLite, confirme a edição e a operação pendente na mesma transação. Preserve o identificador da operação e a versão-base do registro após reinícios e atualizações. Coordene instâncias concorrentes para que apenas um processo assuma cada operação pendente por vez e reassuma trabalhos abandonados após uma falha usando o mesmo identificador. Retome na abertura, ao sair da suspensão ou após verificar a conectividade, sem bloquear a interface. Para durabilidade do armazenamento, use [Persistência e recuperação de dados locais](../desktop-local-data-and-recovery/SKILL.md).
- **Reconcilie os resultados do servidor.** Vincule a idempotência à conta e à operação corretas. Se cair a conexão depois que o servidor confirmar a gravação, reenvie com o mesmo identificador e recupere o resultado original. Aplique confirmações somente à conta e à operação de origem. Preserve edições rejeitadas ou em conflito quando a política permitir e mostre as duas versões quando o usuário precisar decidir.
- **Verifique o build instalado.** Edite offline, encerre o processo, reabra e confirme que a fila continua disponível. Suspenda durante um envio e interrompa a resposta depois que o servidor confirmar a gravação. Ao retomar, verifique que houve um único efeito no servidor. Repita com outra instância, troca de conta durante o envio, edição ou exclusão remota e atualização com operações pendentes. Registre os estados de pendência, confirmação, conflito e falha e os resultados por sistema.

## Skills relacionadas

- [cache-strategy-and-invalidation](../cache-strategy-and-invalidation/SKILL.md) para políticas de cache e invalidação.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reenvios e confirmação de operações incertas.
- [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) para edição simultânea por vários usuários.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
