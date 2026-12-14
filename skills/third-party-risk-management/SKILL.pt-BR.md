---
name: third-party-risk-management
description: "Use when managing ongoing third-party risk (TPRM) for contracted vendors, monitoring supplier evidence, reassessing criticality or verifying offboarding. Use para gerenciar riscos de terceiros (TPRM), reavaliar fornecedores contratados, monitorar evidências e verificar o desligamento."
---

# Gestão contínua de riscos de terceiros

## Parte 1 — Leitura e diagnóstico

1. Para cada serviço contratado, reúna contrato, responsável interno, integrações, dados tratados, locais de processamento, subcontratados, acessos humanos e técnicos e dependências de continuidade. Confirme as fontes e marque informações ausentes.
2. Classifique o risco inerente pela sensibilidade dos dados, privilégios, impacto de indisponibilidade e dificuldade de substituição. Use os critérios aprovados da organização e justifique a classificação. Separe risco residual após controles verificados.
3. Compare as obrigações com evidências atuais. Confira emissor, escopo, período, exceções e validade de certificados e relatórios. Um certificado de outro serviço não comprova cobertura. Confira prazos de notificação de incidentes e obrigações de devolução ou eliminação de dados.

Em **modo somente leitura**, entregue o inventário e o registro de riscos em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não contate terceiros nem altere acessos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e testes

1. Implemente no sistema existente um registro por fornecedor e serviço com criticidade, evidência protegida, responsável, pendências, decisão e próxima revisão. Restrinja o acesso aos documentos e retenha apenas os dados necessários.
2. Agende reavaliações por criticidade e lembretes antes do vencimento. Reabra a análise após incidentes, mudanças de subcontratado, escopo ou privilégios. Agrupe alertas repetidos e encaminhe atrasos ao responsável pelo risco.
3. Compare acessos efetivos com a necessidade contratual. Vincule cada desvio a uma correção, prazo e evidência de validação. Registre aceitação de risco apenas por autoridade competente e com vencimento. Não suspenda serviços críticos automaticamente por falta de documento.
4. Na saída autorizada, confirme a continuidade do serviço e a transferência de dados. Revogue contas, integrações e chaves, verifique o bloqueio na origem e no destino e obtenha evidência de devolução ou eliminação. Mantenha exceções de retenção legal com prazo e responsável.
5. Simule certificado vencido, evidência fora do escopo, troca de subcontratado e revogação parcial. Verifique o escalonamento sem duplicidade e impeça encerramento enquanto houver acesso residual ou obrigação sem tratamento.

Entregue o registro de riscos atualizado, decisões, testes, alertas configurados e pendências com responsáveis e datas.

### Exemplo

Ao trocar o subcontratado de uma folha de pagamento, reabra a revisão do fornecedor, confira os locais de tratamento e confirme que o prestador anterior perdeu acesso antes de encerrar a transição.

## Skills relacionadas

- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) para seleção inicial.
- [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) para recertificação de acessos e evidências de conformidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
