---
name: security-compliance-controls-and-evidence
description: "Use when mapping security controls to a framework such as SOC 2, ISO 27001, or PCI DSS, assessing gaps, and collecting audit evidence. Use para mapear controles de segurança a frameworks como SOC 2, ISO 27001 ou PCI DSS, avaliar lacunas e reunir evidências de auditoria."
---

# Controles de conformidade e evidências

Esta skill trata de **demonstrar que controles existem e funcionam**. Direitos do titular e consentimento ficam em `../privacy-rights-and-consent-management/SKILL.md`, trilhas de auditoria técnicas em `../security-audit-logging/SKILL.md`, acesso em nuvem em `../cloud-iam-least-privilege/SKILL.md`, retenção em `../data-retention-lifecycle/SKILL.md` e revisão de código em `../cybersecurity-review/SKILL.md`. Esta skill não substitui auditor, assessor ou aconselhamento jurídico, e não declara conformidade nem certificação.

## Parte 1 — Leitura e diagnóstico

1. Defina o framework e o escopo com os responsáveis: sistemas, ambientes, dados, versão do padrão, período de auditoria e tipo de relatório. Sem escopo definido, registre a premissa.
2. Monte a matriz `controle do framework | requisito | controle técnico ou processo existente | responsável | evidência | frequência`. Reaproveite um mesmo controle para vários requisitos e marque os que dependem de processo humano (revisão de acessos, treinamento, gestão de fornecedores), não só de configuração.
3. Verifique cada controle com evidência real e atual, não com política escrita: configurações exportadas, tickets de mudança, revisões de acesso, resultados de varredura, logs e testes de restauração. Classifique como atendido, parcial, ausente ou não aplicável, com justificativa.
4. Priorize as lacunas por risco e esforço, e identifique evidências que expiram ou que dependem de coleta manual recorrente.

Em **modo somente leitura**, entregue a matriz e os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar sistemas nem enviar dados a terceiros.

## Parte 2 — Implementação e validação

1. Corrija as lacunas técnicas com a skill especializada de cada tema (acesso, segredos, logs, retenção, backup, gestão de mudanças) e registre a mudança como evidência.
2. Automatize a coleta recorrente quando possível (exportação de configuração, relatórios de acesso, resultados de CI) e guarde as evidências com data, origem e integridade, em local restrito, sem segredos nem dados pessoais desnecessários.
3. Crie os processos que faltam com dono, frequência e registro: revisão periódica de acessos, resposta a incidentes testada, gestão de fornecedores e exceções com prazo.
4. Faça uma verificação interna antes da auditoria: amostre controles, confirme que a evidência prova o que afirma e corrija o que estiver desatualizado.
5. Registre decisões e exceções com responsável e validade, e mantenha a matriz atualizada quando sistemas ou o padrão mudarem.

## Entrega

Entregue a matriz de controles, o estado por requisito, as lacunas priorizadas, as evidências coletadas (ou o procedimento de coleta) e o que depende de decisão humana ou de auditor externo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para o requisito de revisão periódica de acessos privilegiados, exporte a lista atual de administradores, compare com o quadro de pessoas autorizadas, registre as remoções e guarde o relatório datado como evidência, com responsável e próxima data de revisão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
