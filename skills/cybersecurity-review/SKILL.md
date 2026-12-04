---
name: cybersecurity-review
description: Use when reviewing code or a pull request for security vulnerabilities, checking project dependencies for affected versions, or triaging CVE and security advisories.
---

# Revisão de segurança

Revise o código, verifique as dependências e investigue os alertas de CVE nessa ordem. Cada conclusão deve indicar a evidência disponível e a ação recomendada.

## 1. Revisar código ou PR

- Identifique a revisão analisada. Em um PR, compare com a base e leia o contexto das mudanças. Indique se cada achado foi introduzido pelo PR, é preexistente ou tem origem indeterminada.
- Examine autenticação, autorização, validação de entrada, consultas a bancos, tratamento de segredos e dados sensíveis e configurações de segurança conforme o escopo da mudança.
- Para cada achado, cite arquivo e linha, descreva o impacto, indique as condições observadas e proponha uma correção. Preserve o sigilo de credenciais e dados sensíveis.

## 2. Verificar dependências

- Use manifestos e lockfiles para identificar o ecossistema, o nome do pacote e a versão resolvida. Registre se cada dependência afetada é direta ou transitiva e, quando houver evidência, se faz parte do ambiente de produção.
- Use auditorias disponíveis e bases como [OSV](https://osv.dev/) e [GitHub Advisory Database](https://github.com/advisories) para encontrar avisos. Leve os alertas encontrados para a etapa 3.
- Quando só houver uma faixa declarada, registre a versão instalada como desconhecida. Indique a informação necessária para confirmar se a dependência é afetada.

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

Resuma o escopo e apresente as três etapas na ordem executada. Para cada achado, informe gravidade, evidência local, estado da aplicabilidade, impacto e ação recomendada. Para alertas externos, inclua identificadores, links oficiais e data de consulta. Priorize as correções considerando a exposição observada, o impacto e a exploração conhecida. Registre limitações e diga o que verificar após a correção.

### Exemplo de triagem

O aviso oficial lista a versão resolvida no lockfile como afetada. A faixa da NVD diverge, então registre ambas e use a faixa do mantenedor para esse pacote. A aplicabilidade à versão está confirmada e a exposição em produção permanece indeterminada até verificar a configuração. Recomende a versão corrigida informada pelo mantenedor e confirme a nova resolução no lockfile após a atualização.
