---
name: cybersecurity-review
description: Use when reviewing code or a pull request for security vulnerabilities, checking project dependencies for affected versions, or triaging CVE and security advisories. Use também para revisão de segurança, vulnerabilidades em código ou PR, auditoria de dependências e triagem de CVEs.
---

# Revisão de segurança

Revise o código, verifique as dependências e investigue os alertas de CVE nessa ordem. Cada conclusão deve indicar a evidência disponível e a ação recomendada.

**Modo de execução:** esta skill é somente leitura: não edite código, dependências nem configurações. Entregue o relatório e encaminhe as correções, quando autorizadas, a [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md).

## 1. Revisar código ou PR

- Identifique a revisão analisada. Em um PR, compare com a base e leia o contexto das mudanças. Indique se cada achado foi introduzido pelo PR, é preexistente ou tem origem indeterminada.
- Examine autenticação, autorização, validação de entrada, consultas a bancos, tratamento de segredos e dados sensíveis e configurações de segurança conforme o escopo da mudança.
- Para cada achado, cite arquivo e linha, descreva o impacto, indique as condições observadas e proponha uma correção. Preserve o sigilo de credenciais e dados sensíveis.

## 2. Verificar dependências

- Use manifestos e lockfiles para identificar o ecossistema, o nome do pacote e a versão resolvida. Registre se cada dependência afetada é direta ou transitiva e, quando houver evidência, se faz parte do ambiente de produção.
- Use auditorias disponíveis e bases como [OSV](https://osv.dev/) e [GitHub Advisory Database](https://github.com/advisories) para encontrar avisos. Leve os alertas encontrados para a etapa 3.
- Quando só houver uma faixa declarada, registre a versão instalada como desconhecida. Indique a informação necessária para confirmar se a dependência é afetada.
- Em monorepos híbridos, audite todos os ecossistemas presentes no repositório (JS/TS, Python, Go, Java/.NET, Docker etc.) a partir de todos os manifestos, lockfiles e `Dockerfile`s, mesmo quando o pedido ou diff focar um único diretório. Verifique workflows de CI (`paths`, `paths-ignore`, filtros por pacote ou matrizes condicionais) para confirmar se auditorias de segurança ou dependências de ecossistemas sem diff estão sendo puladas e registre lacunas de cobertura como achado.
- Em ambiente offline ou com scanner/base externa indisponível (`npm audit`, `pip-audit`, `trivy` etc.), conclua a inspeção local de manifestos e lockfiles e registre cada verificação pendente (ecossistema, ferramenta/fonte ausente e comando ou consulta necessários) com estado `pendente de verificação`, sem inferir ausência de vulnerabilidade.

## 3. Investigar alertas de CVE

| Fonte | Uso |
| --- | --- |
| Aviso oficial do mantenedor ou fornecedor | Confirmar produto, versões afetadas e corrigidas, condições de exposição e correções retroportadas |
| [CVE Program](https://www.cve.org/) | Verificar o identificador e o estado do registro, inclusive registros rejeitados |
| [NVD](https://nvd.nist.gov/) | Consultar severidade, configuração afetada e referências complementares |
| [OSV](https://osv.dev/) e [GitHub Advisory Database](https://github.com/advisories) | Cruzar identificadores e faixas específicas do ecossistema |
| [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Verificar se há exploração conhecida registrada no catálogo |

- Agrupe aliases como CVE e GHSA para evitar duplicatas. Compare a versão resolvida com as faixas publicadas e verifique as condições de exposição usando o código e a configuração disponíveis.
- Em caso de divergência, registre as faixas de cada fonte e a data de consulta. Dê precedência ao aviso oficial que corresponda ao produto, ecossistema e distribuição exatos. Indique a incerteza quando essa correspondência ficar em aberto.
- A ausência no KEV deixa a exploração em aberto. Se uma fonte estiver indisponível, indique a consulta pendente. Baseie a triagem em evidências do projeto e em avisos publicados.

## Entregar o relatório

Resuma o escopo, a cobertura por ecossistema e as três etapas na ordem executada. Reporte cada achado no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, informando impacto e, para alertas externos, identificadores, links oficiais e data de consulta. Priorize correções por exposição observada, impacto e exploração conhecida, registrando limitações, verificações pendentes e o que revalidar após corrigir.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo de triagem

O aviso oficial lista a versão resolvida no lockfile como afetada. A faixa da NVD diverge, então registre ambas e use a faixa do mantenedor para esse pacote. A aplicabilidade à versão está confirmada e a exposição em produção permanece indeterminada até verificar a configuração. Recomende a versão corrigida informada pelo mantenedor e confirme a nova resolução no lockfile após a atualização.

## Skills relacionadas

- [smart-contract-development-and-security](../smart-contract-development-and-security/SKILL.md) para revisar smart contracts.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
