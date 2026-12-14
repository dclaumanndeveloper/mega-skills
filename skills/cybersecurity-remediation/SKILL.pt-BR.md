---
name: cybersecurity-remediation
description: Use when implementing and verifying fixes from a cybersecurity-review report covering code, vulnerable dependencies, or CVE findings. Use também para corrigir e verificar vulnerabilidades de código, dependências e CVEs apontadas em revisão de segurança.
---

# Correção de vulnerabilidades

Use o relatório de `cybersecurity-review` como entrada. Verifique cada achado na revisão atual, corrija os que se aplicam e registre o resultado por achado.

## 1. Confirmar os achados

- Identifique o relatório, a revisão analisada e o SHA atual. Confira cada evidência no código, na configuração ou no lockfile atual. Preserve mudanças locais do usuário.
- Siga a prioridade do relatório. Revise a prioridade se a exposição ou o impacto no checkout atual forem diferentes e explique o motivo.
- Registre como já corrigido o achado cuja correção esteja presente e verificada. Quando faltar evidência, identifique o dado ou artefato específico que permitiria confirmar a aplicabilidade e prossiga com as correções independentes.

## 2. Aplicar as correções

- Para achados de código, corrija a causa no ponto em que a regra de segurança deve ser aplicada. Preserve o comportamento legítimo e cubra a regra com testes locais que verifiquem os resultados esperados.
- Para dependências, use a faixa corrigida publicada pelo mantenedor para o produto e ecossistema correspondentes. Use o gerenciador do projeto para atualizar o manifesto e o lockfile conforme necessário. Para uma transitiva, identifique todas as cadeias relevantes e prefira atualizar as dependências diretas que a introduzem. Confira todas as instâncias resolvidas do pacote.
- Quando a correção estiver bloqueada, registre o impedimento. Se houver mitigação aplicável, registre o risco residual e a condição para concluir a correção definitiva.

## 3. Verificar e entregar

- Execute os testes relevantes e as verificações de segurança disponíveis. Para dependências, compare as versões resolvidas antes e depois com a faixa afetada e confira o lockfile gerado. Revise o diff final para confirmar o escopo da alteração.
- Entregue um resumo por achado com identificador, estado, arquivos alterados, evidência e resultado da verificação. Para dependências, inclua as versões anterior e nova. Indique verificações que ficaram pendentes.

| Estado | Critério |
| --- | --- |
| Corrigido | Mudança aplicada e verificada |
| Já corrigido | Correção presente antes das edições e verificada |
| Aplicabilidade descartada | Evidência atual demonstra que o achado está fora do escopo afetado |
| Mitigado | Exposição reduzida e risco residual registrado |
| Pendente | Evidência, correção ou verificação ainda necessária |

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma dependência transitiva afetada aparecer em duas cadeias, atualize as dependências diretas correspondentes conforme necessário. Confira no lockfile que cada resolução saiu da faixa afetada, rode os testes relevantes e registre as versões anterior e nova. Se uma cadeia continuar afetada, registre o achado como pendente e identifique a cadeia restante.
