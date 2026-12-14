---
name: sensitive-code-ownership
description: "Use when auditing responsibility for security-sensitive code or updating and validating CODEOWNERS. Use ao mapear responsáveis pelo código sensível e corrigir a cobertura de revisão."
---

# Responsáveis por código sensível

## Parte 1 — Leitura e diagnóstico

1. Identifique a branch base e classifique as áreas sensíveis pelo conteúdo e pelas responsabilidades do projeto. Inclua autenticação, autorização, criptografia, gestão de segredos e pipelines de publicação conforme o escopo.
2. Leia o arquivo CODEOWNERS efetivo e o catálogo de serviços. Aplique as regras de precedência e sintaxe da plataforma. Cruze a responsabilidade declarada com histórico Git e evidências de manutenção, registrando período e limites da amostra. Trate atividade histórica como indício, com confirmação da equipe responsável antes de atribuir propriedade.
3. Registre arquivos e módulos sem cobertura, responsáveis inválidos ou sem acesso de revisão, divergências com o catálogo e áreas que dependem de uma única pessoa. Indique a evidência, o impacto, a equipe a consultar e o critério de aceite. Para auditoria, encerre após o relatório.

## Parte 2 — Implementação e validação

1. Atualize o CODEOWNERS efetivo com as equipes confirmadas. Preserve as regras aplicáveis a outras áreas e ordene os padrões conforme a precedência da plataforma. Inclua o próprio arquivo de responsáveis no escopo de proteção quando previsto pela política.
2. Verifique a sintaxe, os acessos das equipes e a regra efetiva para caminhos representativos, inclusive padrões sobrepostos. Confira as configurações de proteção da branch para distinguir solicitação de revisão e aprovação obrigatória. Altere essas configurações somente quando a tarefa autorizar.
3. Valide o encaminhamento com uma análise dos caminhos alterados ou um PR de teste autorizado. Registre quais revisores a plataforma solicita, se a aprovação é exigida e quais verificações ficaram pendentes.
4. Entregue as mudanças, a matriz de cobertura antes e depois e os casos que ainda dependem de confirmação. Vincule o catálogo de serviços se ele fornecer a fonte de verdade das equipes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o código de autenticação não tem revisor designado, mapeie os arquivos sensíveis, atualize o CODEOWNERS com as pessoas responsáveis e confirme que um PR nessa pasta exige a aprovação delas.

## Referência e skills relacionadas

- [OpenAI Skills — security-ownership-map](https://github.com/openai/skills/tree/main/skills/.curated/security-ownership-map) para análise de responsabilidade baseada no histórico Git. Esta skill acrescenta integração com o catálogo, correção e validação do encaminhamento de revisão.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) para confirmar responsáveis pelos serviços.
- [security-threat-modeling](../security-threat-modeling/SKILL.md) para identificar fronteiras e componentes críticos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
