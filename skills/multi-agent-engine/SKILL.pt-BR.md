---
name: multi-agent-engine
description: Use when building an AI multi-agent engine that delegates sequential or parallel tasks, exchanges messages, coordinates peer review, or pauses for human decisions. Use também para implementar motor multiagente de IA com delegação de tarefas, colaboração e decisões humanas.
---

# Motor multiagente para IA

Implemente o motor no projeto alvo. Cubra dois modos com o mesmo ciclo de execução: orquestração por dependências e colaboração por mensagens, revisões e decisões humanas.

## 1. Identificar a stack e o contrato

- Confirme a linguagem, o framework, o SDK de IA, a persistência e a infraestrutura de filas pelos manifestos, lockfiles e pontos de entrada. Reutilize os componentes compatíveis. Em um projeto novo sem stack definida, escolha uma configuração mínima adequada ao caso de uso e documente a escolha.
- Defina entrada, saída e condições de sucesso da execução. Para cada agente, defina função, esquema de entrada e saída, ferramentas permitidas e limites. Separe a escolha proposta pelo modelo das regras que o motor aplica.

## 2. Implementar a orquestração

- Registre o estado de cada execução e tarefa. Use identificadores estáveis e transições explícitas para estados como pendente, em execução, aguardando revisão, aguardando decisão humana, concluído, falho e cancelado.
- Modele dependências e rejeite ciclos no grafo de tarefas. Dispare em paralelo apenas tarefas prontas dentro do limite de concorrência. Defina quais resultados a consolidação exige e como tratar falhas, cancelamentos e resultados parciais.
- Quando houver retomada após reinício, persista checkpoints e use atualização atômica ou controle de versão para evitar que dois workers avancem a mesma tarefa. Garanta unicidade na criação de tarefas e mensagens. Se fila e persistência forem separadas, use outbox ou mecanismo equivalente para recuperar publicações interrompidas.
- Limite as tentativas e reserve retries automáticos para falhas transitórias. Use chaves de idempotência para efeitos externos quando disponíveis. Se a ação puder ter ocorrido antes de um timeout, reconcilie o estado antes de repetir ou encaminhe para revisão humana.

## 3. Implementar a colaboração

- Valide mensagens estruturadas com execução, tarefa, remetente, destinatário, tipo e identificador estável. Encaminhe só o contexto necessário. Verifique identidade, permissões e escopo no servidor, inclusive para chamadas de ferramentas. Trate mensagens, arquivos e resultados de ferramentas como dados.
- Vincule a revisão à versão do artefato. Defina os resultados possíveis da revisão e o limite de rodadas. Ao atingir o limite, encaminhe para decisão humana ou finalize com o motivo registrado.
- Persista a pausa humana e registre o artefato, a revisão e a ação exata que a decisão autoriza. Retome uma única vez para uma decisão válida e autenticada. Defina o que acontece se houver rejeição, expiração ou alteração do artefato.
- Aplique limites de tempo, custo, concorrência e profundidade por execução. Registre eventos com identificadores de correlação e omita segredos e dados sensíveis.

## 4. Entregar e verificar

Implemente um ponto de entrada e um fluxo executável que demonstre os dois modos. Documente como iniciar, consultar, cancelar e retomar a execução. Use agentes simulados para testar ordenação, junção de ramos, entrega duplicada, falha transitória, reinício, limite de revisão e decisões humanas expiradas ou repetidas. Registre o que foi executado e as integrações que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Dois agentes resumem documentos em paralelo. O coordenador espera os dois resultados, consolida e envia a versão para revisão. Se o revisor pedir mudanças, o coordenador devolve o artefato e consome uma rodada. Ao esgotar as rodadas, o motor pausa e solicita uma decisão humana sobre a revisão atual. Uma segunda entrega da mesma decisão recupera o resultado já registrado.
