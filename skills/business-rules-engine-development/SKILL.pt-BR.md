---
name: business-rules-engine-development
description: "Use when building a reusable business rules engine with a JSON interpreter, visual rule editor, simulation and hot-swappable revisions. Use para implementar motor de regras de negócio configurável com JSON, editor visual, simulação e ativação sem recompilar."
---

# Desenvolvimento de motor de regras de negócio

Use para construir o serviço de avaliação e a administração de regras no projeto alvo. Para especificar uma decisão isolada e sua tabela, use business-decision-table-design.

## Parte 1 — Análise e planejamento

1. Detecte linguagem, persistência, autenticação, camada administrativa e testes. Inventarie condicionais dispersas, responsáveis, consumidores e efeitos externos. Registre casos atuais e resultados esperados antes de substituir código.
2. Converta a tabela aprovada em contrato de fatos, tipos, unidades, operadores, resultado padrão e precedência. Mapeie dependências, rejeite ciclos e identifique condições redundantes, contraditórias ou inalcançáveis. Documente sobreposições intencionais e casos não resolvidos.
3. Planeje armazenamento por organização, decisão e revisão imutável. Separe rascunho, aprovação e ponteiro ativo. Defina permissões, vigência, retenção de auditoria, orçamento de latência e comportamento em falhas.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Implemente na stack detectada um esquema JSON versionado com campos e operadores permitidos. Recuse chaves duplicadas ao ler JSON, tipos ambíguos, referências desconhecidas e limites excedidos de tamanho, profundidade e operações. Não use eval, scripts arbitrários ou consultas fornecidas por usuários.
2. Compile a revisão completa antes da ativação. Avalie fatos validados sem efeitos externos com instante e revisão fixos. Retorne resultado, versão, IDs e motivo. Diferencie erro de entrada, ausência de correspondência e decisão válida. Mantenha autorização e efeitos no serviço chamador.
3. Construa API e editor visual acessível com linhas de decisão, seletores tipados, prioridades, validação por campo e comparação de versões. Valide novamente no servidor, isole organizações e use controle de concorrência para impedir perda de edições.
4. Simule rascunho e revisão ativa com os mesmos casos autorizados. Mostre diferenças e regras acionadas sem efetuar pagamentos, gravar decisões de produção ou disparar eventos. Exija aprovação das diferenças intencionais antes de promover.
5. Troque o ponteiro ativo atomicamente. Preserve a revisão de operações em andamento. Armazene regras compiladas em cache limitado por organização, decisão e versão. Atualize réplicas e teste falhas de propagação e retorno à revisão anterior sem reescrever o histórico.
6. Registre autor, alteração, horário, versão e motivo com dados minimizados. Teste limites, empate, ausência de fatos, isolamento, edição concorrente, paridade com o código antigo e rollback. Meça latência p95, memória e acertos de cache antes e depois.

## Referência executável

Se disponíveis, rode `python3 -B scripts/test_engine.py` na pasta da skill. O avaliador em `scripts/engine.py` recebe JSON já decodificado e esquema confiável. Exige todos os fatos referenciados, combina condições com all e escolhe a maior prioridade única. Adapte esse núcleo ao contrato do projeto. Editor, armazenamento e cache exigem implementação e testes no destino.

## Entrega

Entregue código, editor, esquema, migrações, testes, métricas e instruções de ativação e reversão. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique os mesmos critérios e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Informe falhas e verificações pendentes.

### Exemplo

Simule elevar de 100 para 200 o mínimo de um bônus. Para um associado com total 150, confira se permanece o desconto por volume e se a versão ativa continua inalterada.

## Skills relacionadas

- [business-decision-table-design](../business-decision-table-design/SKILL.md)
- [distributed-service-configuration](../distributed-service-configuration/SKILL.md)
- [domain-state-machine-design](../domain-state-machine-design/SKILL.md)
- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
