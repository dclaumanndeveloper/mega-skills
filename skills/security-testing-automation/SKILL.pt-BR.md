---
name: security-testing-automation
description: "Use when adding or tuning automated security testing in CI, including SAST, DAST, secret scanning, and fuzzing, with triage of false positives and merge gating (e.g. SAST, DAST and secret scanning in CI, security scanner false positives, fuzzing in the pipeline). Use para configurar e ajustar testes de segurança automatizados no CI (SAST, DAST, varredura de segredos e fuzzing), com triagem de falsos positivos e bloqueio de merge (p. ex.: SAST, DAST e varredura de segredos no CI, falsos positivos do scanner, fuzzing no pipeline)."
---

# Automação de testes de segurança

Esta skill trata das **ferramentas de teste** que rodam no CI. Permissões e isolamento do pipeline ficam em `../ci-cd-workflow-hardening/SKILL.md`, a revisão manual em `../cybersecurity-review/SKILL.md` e os avisos de dependências em `../dependency-update-automation/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Inventarie linguagens, frameworks, serviços expostos e o pipeline atual. Registre quais verificações já existem (análise estática, varredura de segredos, DAST, fuzzing), onde rodam (PR, branch principal, agendadas), o que bloqueia o merge e quem triaria os resultados.
2. Associe cada risco relevante à técnica adequada. SAST cobre padrões inseguros no código. A varredura de segredos cobre credenciais no histórico e no diff. DAST exercita a aplicação em execução em ambiente de teste. Fuzzing cobre parsers e entradas complexas. Registre o que cada ferramenta não detecta.
3. Meça o ruído de cada ferramenta: tempo de execução, taxa de falsos positivos, achados antigos acumulados e regras que a equipe já ignora. Confirme se a execução em PRs de forks roda sem acesso a segredos e se há alvo isolado e autorizado para o DAST.

Em **modo somente leitura**, entregue a matriz `risco | técnica | ferramenta e gatilho | cobertura atual | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Adicione as ferramentas de forma incremental, com versões fixadas e configuração versionada. Rode análise estática e varredura de segredos em cada PR sobre o diff e em agendamento sobre o histórico. Rode DAST e fuzzing em ambiente isolado, com dados sintéticos e somente contra alvos que você está autorizado a testar.
2. Estabeleça uma linha de base: registre os achados existentes com responsável e prazo, e bloqueie o merge apenas para achados novos acima da severidade acordada. Comece em modo informativo, meça o ruído e só então torne a verificação obrigatória.
3. Defina a triagem. Cada supressão exige motivo, responsável e data de revisão, fica no repositório e passa por revisão. Nunca desative uma regra para obter um pipeline verde sem registrar a justificativa. Encaminhe achados confirmados a `../cybersecurity-remediation/SKILL.md`.
4. Trate segredos encontrados como comprometidos: revogue e rotacione conforme `../secrets-and-credential-management/SKILL.md` antes de limpar o histórico, e impeça que relatórios e logs do CI exponham o valor.
5. Valide que as verificações funcionam. Introduza em uma branch descartável um defeito conhecido, como uma credencial falsa ou um padrão inseguro, e confirme que a ferramenta o detecta e que o merge é bloqueado. Confirme que um PR limpo passa e que a execução em fork não acessa segredos. Acompanhe tempo de pipeline, falsos positivos e achados corrigidos por período.

## Entrega

Entregue a configuração versionada das ferramentas, a linha de base, a política de bloqueio e de supressão, as evidências dos testes de detecção e o plano de implantação gradual e reversão. Registre linguagens, serviços e gatilhos ainda sem cobertura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um repositório sem análise estática, ative a ferramenta em modo informativo por duas semanas, registre os achados existentes como linha de base e passe a bloquear apenas achados novos de severidade alta. Prove a detecção com um padrão inseguro de teste em uma branch descartável.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
