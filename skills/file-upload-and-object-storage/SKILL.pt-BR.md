---
name: file-upload-and-object-storage
description: "Use when designing or implementing backend uploads, presigned direct uploads, or authorized object downloads. Use ao planejar, implementar ou revisar upload de arquivos e armazenamento de objetos."
---

# Upload e armazenamento de arquivos

## Parte 1 — Leitura e planejamento

1. Leia os fluxos de envio e download, o modelo de contas e permissões, o armazenamento atual e os limites do provedor. Identifique os tipos aceitos, tamanhos, cotas, prazos de retenção e casos que exigem retomada.
2. Defina quais fluxos passam pelo backend e quais enviam diretamente ao armazenamento. Documente a autorização de criação e leitura, os estados do arquivo e a política para uploads incompletos, rejeitados e excluídos.
3. Planeje a validação de conteúdo, integridade e tamanho, além de quarentena e verificação antimalware quando exigidas. Defina critérios de aceite para interrupções, concorrência, expiração de links e limpeza de objetos órfãos.
4. Entregue o inventário, as lacunas e o plano priorizado. Para pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Mantenha objetos privados por padrão. Autorize o envio com base na conta e no recurso, gere chaves no servidor e use o nome original apenas como metadado sanitizado. Registre o arquivo e seu estado para reconciliar o banco com o armazenamento.
2. Para upload pelo backend, transmita o conteúdo em fluxo com limites de tamanho e tempo. Valide o tipo por inspeção do conteúdo quando aplicável e encerre o envio em caso de falha. Confirme a persistência antes de marcar o arquivo como recebido.
3. Para upload direto, gere uma URL ou política assinada de curta duração para o método e a chave de uma sessão autorizada. Configure limites no provedor quando suportados e confira tamanho, integridade e vínculo com a sessão na finalização. Use multipart ou retomada quando necessário e encerre sessões abandonadas.
4. Mantenha o objeto recebido indisponível para download enquanto houver validações pendentes. Vincule a finalização à versão validada ou promova o conteúdo validado para uma chave que o cliente não possa sobrescrever. Faça a finalização idempotente e concilie falhas entre armazenamento e banco.
5. Revalide a permissão antes de emitir uma URL assinada de leitura ou servir o conteúdo pelo backend. Encurte a validade do link conforme o caso e use resposta de anexo quando o conteúdo deva ser baixado. Documente retenção, exclusão e limpeza de sessões incompletas.
6. Teste os dois fluxos conforme o escopo, incluindo arquivos inválidos, excesso de tamanho, interrupção e retomada, link expirado, finalização repetida, isolamento entre contas e tentativa de baixar antes da validação. Entregue as alterações e as evidências de teste.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uploads de imagens, gere uma URL assinada de curta duração com tipo e tamanho limitados, valide o arquivo depois do envio e entregue downloads apenas a usuários autorizados.

## Skills relacionadas

- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para finalizações repetidas e reconciliação de estado.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
