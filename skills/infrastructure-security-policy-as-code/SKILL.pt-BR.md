---
name: infrastructure-security-policy-as-code
description: "Use when defining, testing, or enforcing infrastructure security policies against Terraform or OpenTofu plans. Use para versionar e validar controles de segurança de infraestrutura antes de aplicar mudanças."
---

# Políticas de segurança como código para infraestrutura

## Parte 1 — Leitura e diagnóstico

1. Identifique provedores, módulos, versões, ambientes, caminhos de mudança e ferramentas de avaliação já adotadas. Mapeie quem pode alterar a infraestrutura, revisar as regras e aprovar exceções.
2. Converta cada requisito em condição verificável. Priorize exposição pública, criptografia e permissões administrativas conforme o projeto. Registre onde cabe verificar código, plano, configuração efetiva ou combinação dessas fontes.
3. Para cada regra, defina recursos e ações cobertos, gravidade, evidência esperada e tratamento de valores ausentes, nulos, desconhecidos ou sensíveis. Identifique mudanças fora do pipeline e controles complementares para elas.

Em **modo somente leitura**, entregue a matriz `controle | recurso | fonte de evidência | decisão | lacunas` e registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Versione as regras no mecanismo existente ou em ferramenta compatível com o plano. Em cada decisão, informe a regra e o recurso afetado sem expor valores sensíveis. Para controles obrigatórios, bloqueie planos cujo atributo decisivo ainda é desconhecido ou exija verificação equivalente antes da alteração protegida.
2. Teste com planos sintéticos permitidos e negados, campos ausentes, nulos, desconhecidos e sensíveis, além de criação, alteração, substituição e remoção conforme a regra. Verifique que falha de avaliação ou entrada incompleta não libera uma mudança protegida.
3. Registre exceções com regra, recurso, ambiente, justificativa, aprovador e prazo. Teste que exceções expiradas ou fora do escopo não liberam o plano. Proteja a revisão das regras e das exceções no repositório.
4. Vincule a avaliação e a aprovação ao plano salvo, seu digest, commit, ambiente, identidade do estado e versão das regras. Aplique apenas o plano correspondente. Se entradas, plano, estado ou regras mudarem, gere e aprove novamente. Proteja os artefatos do plano e seus logs e serialize aplicações que compartilhem o mesmo estado.
5. Comece em modo de relatório onde apropriado e compare decisões com os responsáveis. Ative bloqueios em etapas e valide em ambiente descartável que um plano permitido avança e um negado ou não revisado é interrompido. Defina como detectar mudanças fora do pipeline pelos controles do provedor e como reverter a versão das regras com revisão.

## Entrega

Entregue regras, casos de teste, integração de CI, registro de exceções e evidências da proteção antes do deploy. Informe recursos, provedores e caminhos de alteração ainda não cobertos.

Consulte `../infrastructure-as-code/SKILL.md` para o fluxo de plano e aplicação e `../ci-cd-workflow-hardening/SKILL.md` para permissões do pipeline. Em instalação parcial, use os mecanismos equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para impedir buckets públicos, escreva uma política que avalia o plano do Terraform, teste com um plano que viola a regra e outro que a cumpre e bloqueie a aplicação quando a política falhar.
