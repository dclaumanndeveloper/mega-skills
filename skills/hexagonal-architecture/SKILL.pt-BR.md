---
name: hexagonal-architecture
description: "Use when application rules are tightly coupled to frameworks, databases, queues, or external APIs, or when a use case needs ports and adapters (e.g. ports and adapters, business logic coupled to the framework or ORM, testable domain with fakes). Use ao aplicar ou revisar arquitetura hexagonal (p. ex.: portas e adaptadores, regra de negócio acoplada ao framework ou ORM, domínio testável com dublês)."
---

# Arquitetura hexagonal com portas e adaptadores

## Parte 1 — Leitura e diagnóstico

1. Rastreie um caso de uso a partir da entrada real, como HTTP, consumidor de fila ou CLI, até os efeitos externos. Identifique regras, dependências, transações e contratos observáveis. Examine validação, autenticação e autorização, erros, repetição, observabilidade e dados existentes.
2. Marque dependências de infraestrutura que atravessam o limite da aplicação ou dificultam testes. Identifique quais precisam de portas e quais podem seguir como chamadas diretas internas. Defina as portas em termos da necessidade do caso de uso e registre suas garantias, como atomicidade, ordenação, resultado indeterminado, idempotência ou consistência eventual quando aplicáveis.
3. Escolha um fluxo representativo e registre o comportamento atual e os critérios de aceitação. Delimite o que é regra de domínio, orquestração da aplicação, tradução de transporte e integração externa. Use `domain-driven-architecture` se a propriedade das regras entre módulos precisar ser esclarecida. Em modo de revisão, entregue o mapa, os achados e a sequência proposta.

## Parte 2 — Implementação e validação

1. Mova a orquestração para o caso de uso e preserve as invariantes no domínio ou módulo que as possui. Mantenha a direção das dependências voltada para o núcleo. O adaptador de entrada traduz a mensagem e o resultado para o protocolo externo. O adaptador de saída implementa a porta e traduz tipos e falhas do fornecedor. Faça a composição no ponto de inicialização já usado pela aplicação.
2. Ligue o fluxo refatorado aos pontos de entrada reais. Preserve o contrato público e as garantias de transação, autorização e processamento aplicáveis. Quando um caso de uso combinar efeitos locais e remotos, registre onde o estado muda e como recuperar operações interrompidas. Para efeitos que precisem sobreviver a uma falha do processo, registre a intenção e a chave de idempotência antes do envio. Em timeout remoto, trate o resultado como indeterminado até confirmar no destino antes de repetir uma operação com efeito.
3. Teste o caso de uso com substitutos que preservem a semântica das portas, incluindo falhas relevantes. Teste adaptadores com banco, fila ou serviço de teste representativo e confira mapeamento, persistência, transação e tradução de falhas. Valide pelo ponto de entrada normal ao menos um cenário de sucesso e um de falha, incluindo repetição quando aplicável.
4. Use `architecture-tests-and-module-boundaries` para proteger as regras de dependência que importam para o fluxo. Amplie a refatoração somente após validar o primeiro fluxo, registrando dependências remanescentes e as etapas de adoção.

Entregue o mapa de dependências, as portas e os adaptadores do fluxo, o impacto nos contratos e os resultados dos testes. Identifique verificações que dependam de infraestrutura indisponível.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma regra de negócio chama diretamente o ORM e uma API externa, defina portas para esses acessos, mova a regra para um caso de uso independente e teste-o com adaptadores falsos.
