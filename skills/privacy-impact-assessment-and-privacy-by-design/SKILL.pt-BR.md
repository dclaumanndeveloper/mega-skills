---
name: privacy-impact-assessment-and-privacy-by-design
description: "Use when assessing the privacy impact of a new feature, system, or data use before building it: personal data mapping, legal basis, minimization, risks, safeguards, and a documented decision (DPIA/RIPD). Use para avaliar o impacto à privacidade de uma nova funcionalidade, sistema ou uso de dados antes de construí-lo: mapeamento de dados pessoais, base legal, minimização, riscos, salvaguardas e decisão documentada (DPIA/RIPD)."
---

# Avaliação de impacto à privacidade e privacidade desde a concepção

Esta skill trata de **decidir e documentar como dados pessoais serão usados antes de construir**. O atendimento de pedidos de titulares e o consentimento ficam em [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md), o vazamento por exportações em [data-loss-prevention](../data-loss-prevention/SKILL.md), a modelagem de ameaças em [security-threat-modeling](../security-threat-modeling/SKILL.md), o risco de sistemas de IA em [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) e as técnicas estatísticas de proteção em [differential-privacy-for-analytics](../differential-privacy-for-analytics/SKILL.md). Esta skill não substitui a opinião jurídica; registre o que precisa da revisão de quem responde pela proteção de dados.

## Parte 1 — Leitura e planejamento

1. Descreva a proposta: objetivo, quem se beneficia, funcionalidades, volume e público (inclusive crianças e outros grupos vulneráveis) e o que acontece se a proposta não for feita. Confirme se há dados pessoais, dados sensíveis ou decisões automatizadas e se a avaliação de impacto é exigida ou recomendada.
2. Mapeie o fluxo dos dados pessoais: quais campos, de onde vêm, por que são necessários, onde são armazenados, quem acessa, com quem são compartilhados (inclusive operadores e transferências internacionais), por quanto tempo são guardados e como são eliminados.
3. Identifique a base legal de cada finalidade (consentimento, contrato, obrigação legal, legítimo interesse, proteção do crédito, entre outras) e, quando for legítimo interesse, registre o teste de necessidade e de equilíbrio com os direitos do titular.
4. Liste as expectativas razoáveis do titular e o que seria uma surpresa desagradável. Se a avaliação esbarra em tema jurídico, registre as perguntas para quem responde pela proteção de dados.

Em **modo somente leitura**, entregue os achados sobre o uso de dados pessoais na proposta no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Aplique a minimização: colete só os campos necessários, use dados agregados, pseudonimizados ou anonimizados quando bastar, reduza a retenção e separe os dados de identificação dos de análise. Remova o que não tem finalidade definida.
2. Avalie os riscos para as pessoas, não só para a empresa: acesso indevido, uso para outra finalidade, discriminação, exposição, perda de controle e decisões injustas. Classifique cada risco por probabilidade e gravidade, com a justificativa.
3. Defina as salvaguardas por risco: controles técnicos (criptografia, controle de acesso, registro de acessos, mascaramento), organizacionais (treinamento, contratos com operadores) e de transparência (aviso claro, canal para exercer direitos, opção de recusar). Registre o risco residual e quem o aceita.
4. Projete para a privacidade por padrão: o valor mais protetor como padrão, consentimentos separados por finalidade, retirada tão fácil quanto a concessão e telas que explicam em linguagem simples.
5. Decida e documente: seguir, seguir com condições, redesenhar ou não seguir, com o responsável, a data e a revisão futura. Quando o risco residual continuar alto, escale para a autoridade interna e, se exigido, consulte a autoridade de proteção de dados antes de iniciar.
6. Transforme as condições em itens verificáveis no backlog e confirme no lançamento, conforme [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md). Reavalie quando a finalidade, os dados, os fornecedores ou a escala mudarem.

## Entrega

Entregue a descrição do tratamento, o mapa dos dados, as bases legais, os riscos com classificação, as salvaguardas e o risco residual, a decisão documentada com responsável, as condições de lançamento e o calendário de reavaliação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um recurso que recomenda conteúdo com base no histórico de uso, registre os campos usados, troque o identificador por pseudônimo, limite a retenção a 90 dias, ofereça desativar a personalização com um toque e documente o risco residual aceito pelo responsável antes do lançamento.

## Skills relacionadas

- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) para atender pedidos de titulares depois do lançamento.
- [security-threat-modeling](../security-threat-modeling/SKILL.md) para mapear ameaças aos dados avaliados.
- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) para avaliar sistemas de IA que usam dados pessoais.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
