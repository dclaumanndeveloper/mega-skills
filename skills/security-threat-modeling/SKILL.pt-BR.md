---
name: security-threat-modeling
description: "Use when producing a repository-grounded threat model or implementing and validating its defensive controls. Use ao mapear ameaças e validar controles de segurança."
---

# Modelagem de ameaças e validação de controles

## Parte 1 — Leitura e modelagem

1. Defina o sistema, ambiente e fluxos no escopo. Leia código, rotas, contratos e configurações de deploy. Use diagramas C4 existentes como ponto de partida e confronte-os com as fontes do projeto.
2. Mapeie ativos, entradas, atores, fluxos de dados e fronteiras de confiança. Vincule cada fluxo à evidência e registre o que depende de configuração ou permanece incerto.
3. Para cada ameaça, descreva o ativo, a fronteira, a condição necessária, a consequência e os controles existentes. Priorize impacto e probabilidade com justificativa e atribua confiança às conclusões. Use cenários conceituais e evidências de arquitetura.
4. Entregue o diagrama atualizado e uma tabela com ameaça, evidência, prioridade, controle proposto, responsável e critério de aceite. Em pedidos de diagnóstico, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Converta as prioridades em controles verificáveis. Reutilize a autenticação, a autorização e a gestão de segredos do projeto. Priorize medidas que reduzam exposição e acesso a dados sensíveis.
2. Implemente os controles no escopo autorizado. Verifique os requisitos por testes de política e regressão com contas e dados fictícios. Cubra decisões permitidas e negadas, isolamento e falhas seguras nas integrações relevantes.
3. Atualize o modelo com evidências de validação, controles pendentes e risco residual. Vincule decisões arquiteturais e indique quando revisar o modelo, como na abertura de uma interface pública ou mudança de fronteira de confiança.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um serviço de upload, desenhe o fluxo de dados e as fronteiras de confiança, liste as ameaças por categoria, priorize e verifique no código se os controles correspondentes existem.

## Referência e skills relacionadas

- [OpenAI Skills — security-threat-model](https://github.com/openai/skills/blob/main/skills/.curated/security-threat-model/SKILL.md), referência para escopo, evidências e priorização. Esta skill acrescenta integração com C4 e acompanhamento dos controles até a validação.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) para diagramas e ADRs.
- [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) para correções com evidências.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
