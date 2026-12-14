---
name: incident-evidence-preservation
description: "Use when collecting, verifying, or retaining authorized digital evidence during a security incident (e.g. we were hacked, preserve logs and disk images, chain of custody, forensic evidence). Use para coletar, preservar e verificar evidências digitais em incidentes de segurança (p. ex.: fomos invadidos, preservar logs e imagens de disco, cadeia de custódia, evidência forense)."
---

# Preservação de evidências digitais em incidentes

## Parte 1 — Leitura e diagnóstico

1. Identifique o caso, o escopo autorizado, as fontes e os responsáveis. Inclua logs, configurações, registros de acesso e snapshots relevantes. Priorize fontes que podem expirar ou ser alteradas durante contenção e recuperação. Coordene a coleta com a resposta ao incidente.
2. Registre intervalo, fuso de origem, confiabilidade do relógio e limitações de cobertura. Defina o método suportado menos intrusivo e anote possíveis alterações causadas pela coleta. Identifique requisitos de retenção, armazenamento e privacidade.
3. Defina quem pode coletar, custodiar, analisar e compartilhar cada item. Combine critérios de integridade e continuidade da custódia e como registrar itens ausentes, incompletos ou corrompidos.

Em **modo somente leitura**, entregue a matriz `fonte | intervalo | risco de perda | responsável | ação proposta`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Use o mecanismo aprovado de exportação ou snapshot. Para cada item coletado, registre identificador, origem, intervalo e horário UTC da coleta, coletor, ferramenta e versão. Registre lacunas, erros e transformações realizadas pela fonte.
2. Calcule um digest criptográfico, como SHA-256, para os bytes coletados na primeira oportunidade e registre-o em manifesto protegido. Verifique o digest em cópias, transferências e recuperação. Guarde o original com acesso restrito, criptografia e proteção contra alteração conforme a política.
3. Analise cópias verificadas. Vincule cada derivação ao original e registre filtros, normalização, redação ou outras alterações. Preserve horários originais e documente as conversões usadas na linha do tempo. Restrinja o compartilhamento ao conteúdo e aos destinatários autorizados.
4. Em cada transferência, registre item, custodiante anterior e novo, horário, finalidade e resultado da verificação de integridade. Mantenha registros de acesso. Aplique retenção, suspensão de descarte quando houver obrigação de preservação e baixa somente conforme a política autorizada.
5. Ensaie com logs fictícios e arquivos sintéticos. Simule fonte ausente, transferência interrompida e digest divergente. Isole cópias não verificadas e registre seu estado. Peça a outro responsável que recupere uma cópia, confira a custódia e rastreie uma conclusão até a fonte, com as limitações explícitas.

## Entrega

Entregue inventário, manifesto de integridade, registro de custódia, referências aos itens e evidências dos testes. Distinga fatos confirmados, lacunas e limitações da coleta.

Consulte `../incident-response/SKILL.md` para contenção e recuperação e `../security-audit-logging/SKILL.md` para geração de eventos. Em instalação parcial, use os procedimentos de preservação aprovados no projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um incidente de acesso indevido, copie os logs relevantes para armazenamento protegido, registre o hash e quem coletou, preserve a ordem de volatilidade e só então inicie a contenção que altera o ambiente.
