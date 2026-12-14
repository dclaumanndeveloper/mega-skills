---
name: serverless-architecture
description: "Use when designing, reviewing, or migrating workloads to serverless functions and managed event triggers, including cold starts, timeouts, concurrency limits, and cost. Use para projetar, revisar e migrar cargas para funções serverless e gatilhos gerenciados: cold start, timeouts, limites de concorrência e custo."
---

# Arquitetura serverless

## Parte 1 — Leitura e diagnóstico

1. Identifique a carga e a plataforma (funções, contêineres sob demanda, orquestração gerenciada), os gatilhos (HTTP, fila, evento de armazenamento, agenda), a latência esperada, o volume e a variação do tráfego. Verifique se o perfil da carga favorece serverless: tráfego irregular, execuções curtas e independentes. Registre quando o custo ou a latência favorecem um serviço sempre ativo.
2. Mapeie os limites da plataforma que afetam o desenho: tempo máximo de execução, memória, tamanho do pacote, concorrência por conta e por função, cota de conexões e comportamento de nova tentativa de cada gatilho. Identifique estado local, sessões, conexões persistentes a bancos e escritas que assumem execução única.
3. Avalie o ciclo de vida: cold start e seu impacto por rota, inicialização fora do handler, dependências pesadas, versões e aliases, variáveis de ambiente, segredos e permissões por função. Procure funções com permissões amplas, funções que se chamam em cadeia síncrona e filas sem fila de mensagens mortas.

Em **modo somente leitura**, entregue a matriz `função ou gatilho | limite relevante | risco | ajuste proposto` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Projete funções sem estado, com uma responsabilidade e entradas validadas. Guarde estado em serviços gerenciados. Torne os handlers idempotentes, pois gatilhos entregam pelo menos uma vez, e use `../idempotency-and-reconciliation/SKILL.md` para efeitos externos e `../transactional-inbox/SKILL.md` para deduplicação.
2. Controle a concorrência para proteger dependências. Defina limites por função, use pool de conexões gerenciado ou proxy para bancos e use filas para absorver picos, com `../rate-limiting-and-backpressure/SKILL.md`. Evite cadeias síncronas e prefira eventos ou orquestração gerenciada com compensação, conforme `../distributed-transactions-and-sagas/SKILL.md`.
3. Reduza o cold start com pacotes menores, inicialização preguiçosa e capacidade reservada apenas onde a latência exigir, e meça o efeito. Fixe versões, publique por alias e mantenha reversão para a versão anterior. Aplique permissões mínimas por função e segredos em gerenciador, conforme `../cloud-iam-least-privilege/SKILL.md`.
4. Configure tempo limite, nova tentativa com recuo, fila de mensagens mortas, alarmes e observabilidade com correlação entre gatilho, função e dependências, conforme `../microservices-observability/SKILL.md`. Modele o custo por invocação, duração e transferência, e compare com a alternativa sempre ativa.
5. Valide em ambiente isolado com carga representativa: pico súbito, nova tentativa duplicada, timeout no meio do processamento, dependência lenta e limite de concorrência atingido. Confirme que não há efeito duplicado, que o banco não esgota conexões e que a latência por percentil atende ao objetivo.

## Entrega

Entregue o desenho por função, os limites e a política de concorrência, a estratégia de nova tentativa e de reversão, o modelo de custo e as evidências dos testes. Registre gatilhos, plataformas e cargas ainda não verificados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma função que processa uploads, torne o handler idempotente pela chave do objeto, limite a concorrência para não saturar o banco, configure fila de mensagens mortas e teste a entrega duplicada do mesmo evento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
