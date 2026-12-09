---
name: offline-first-and-data-sync
description: "Use when adding offline reads, offline edits, or data synchronization to web applications. Use ao planejar, implementar ou testar consulta e edição offline com sincronização."
---

# Aplicações web offline e sincronização de dados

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

### Exemplo

Para um app de anotações que funciona sem conexão, grave as alterações localmente, sincronize quando a rede voltar, defina a regra de conflito e teste a edição simultânea do mesmo item em dois dispositivos.

## Skills relacionadas

- [cache-strategy-and-invalidation](../cache-strategy-and-invalidation/SKILL.md) para políticas de cache e invalidação.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para reenvios e confirmação de operações incertas.
- [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) para edição simultânea por vários usuários.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
