---
name: architecture-documentation-and-decisions
description: "Use when documenting software architecture with C4 diagrams and architecture decision records. Use ao mapear a arquitetura e criar ou atualizar diagramas C4 e registros de decisões arquiteturais."
---

# Documentação de arquitetura com diagramas C4 e ADRs

## Parte 1 — Leitura e planejamento

1. Leia os pontos de entrada, manifests, configurações de deploy, contratos e documentação existente. Identifique sistemas, atores, aplicações, bancos, filas, integrações externas e responsáveis.
2. Registre evidências para elementos e relações. Separe o que está implementado do que está proposto e indique lacunas quando a configuração ou o comportamento implantado não puder ser verificado.
3. Defina o público e as vistas necessárias. Priorize contexto e contêineres do modelo C4 e acrescente componentes ou implantação quando a vista responder a uma dúvida concreta. Identifique decisões que explicam as fronteiras e os contratos.
4. Entregue o inventário, as divergências e o plano de atualização. Para pedidos de revisão, encerre após o diagnóstico.

## Parte 2 — Implementação e validação

1. Crie ou atualize diagramas versionáveis no formato adotado pelo projeto, como Structurizr, Mermaid ou PlantUML. Mantenha os nomes coerentes entre vistas e identifique responsabilidades, direção das relações e protocolos quando conhecidos. No C4, trate contêineres como aplicações ou armazenamentos executáveis ou implantáveis, conforme a arquitetura.
2. Registre cada decisão em um ADR com título, estado, contexto, alternativas consideradas, decisão, consequências e referências. Identifique propostas como propostas. Para decisões históricas sem evidência suficiente, registre a lacuna e mantenha a autoria ou justificativa como desconhecida.
3. Vincule diagramas e ADRs ao código, aos contratos e às configurações pertinentes. Ao substituir uma decisão, preserve o registro anterior e adicione vínculos de substituição nos dois sentidos. Use um índice ou mantenha o existente para facilitar navegação.
4. Renderize os diagramas e confira nomes, fronteiras, direção das relações e referências. Compare as vistas que descrevem o estado atual com as fontes do projeto. Separe vistas futuras e registre limitações, ambientes não verificados e lacunas em integrações.
5. Entregue as fontes dos diagramas, os ADRs e as evidências de validação. Documente como renderizar e atualizar as vistas junto com mudanças relevantes de arquitetura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um sistema sem documentação, produza um diagrama de contexto e de contêineres C4 a partir do código e dos manifestos e registre em um ADR a decisão de usar uma fila, com contexto, alternativas e consequências.

## Skills relacionadas

- [architecture-tests-and-module-boundaries](../architecture-tests-and-module-boundaries/SKILL.md) para validar fronteiras no CI.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) para documentar decisões e etapas de modernização.
- [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) para comparar alternativas antes de decidir.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
