---
name: release-readiness-review
description: Use when reviewing a release candidate, generating a release readiness report, or enforcing release criteria before a production deployment. Use também para revisar candidato a release, emitir parecer de prontidão e validar critérios antes de deploy.
---

# Revisão de release

Emita um parecer para o candidato e ambiente solicitados. Quando o pedido incluir CI, implemente uma verificação obrigatória que controle o caminho real de deploy.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar o candidato e a política

- Confirme repositório, commit, branch ou tag, identificador ou digest do artefato, plataforma e ambiente. Use a política de release existente e registre quais critérios são obrigatórios. Mantenha preview e produção com escopos próprios.
- Use resultados verificáveis da revisão candidata. Se a implantação reconstruir o artefato, verifique o resultado do build efetivamente destinado à implantação. Marque evidências de outra revisão ou ambiente como pendentes.
- Reutilize as verificações de [testes automatizados](../automated-regression-testing/SKILL.md) e o fluxo de deploy correspondente à [Hostinger](../hostinger-auto-deploy/SKILL.md) ou à [Vercel](../vercel-auto-deploy/SKILL.md).

## 2. Revisar as evidências

| Critério | Evidência esperada |
| --- | --- |
| Build e testes | Build bem-sucedido, revisão e artefato identificáveis e verificações obrigatórias concluídas. |
| Segurança | Resultado das verificações exigidas, achados pendentes avaliados pela política e exceções autorizadas com vigência. |
| Configuração | Presença das variáveis exigidas no ambiente correto e dependências disponíveis, com valores de segredos protegidos. |
| Banco e migrations | Ordem de execução, pré-condições, compatibilidade durante a implantação e recuperação de dados quando aplicável. |
| Implantação e reversão | Versão anterior identificada, procedimento de rollback, smoke tests e critérios de interrupção ou reversão. |

Para cada item, registre o estado, a evidência e a ação necessária. Classifique o parecer como **pronto** quando todos os critérios obrigatórios forem satisfeitos, **bloqueado** quando algum falhar e **pendente de verificação** quando faltar evidência obrigatória e não houver falha confirmada.

## 3. Implementar o bloqueio no CI

- Use uma verificação com nome estável e resultado legível pelo CI. Faça a publicação ou promoção depender dela. Falha, cancelamento, ausência de execução ou parecer pendente devem impedir a implantação quando a política exigir o check. Use permissões mínimas e mantenha segredos fora de execuções de código não confiável.
- Vincule o parecer ao mesmo commit, artefato e ambiente usados no deploy. Gere nova verificação quando mudar o candidato. Preserve o processo autorizado para exceções e registre quem aprovou, escopo, justificativa e validade.
- Inventarie caminhos automáticos, incluindo integração Git e pipelines externos. Na Vercel, use as verificações da plataforma quando disponíveis ou condicione a promoção de um deployment de produção preparado ao resultado do CI. Na Hostinger, verifique se o deploy automático do hPanel respeita o bloqueio. Quando não respeitar, integre o caminho autorizado ao CI ou registre que a proteção permanece pendente.
- Valide um candidato que passa e um que falha ou fica pendente, confirmando que a publicação só pode ocorrer no primeiro caso. Use ambiente de teste quando disponível. Se faltar acesso, entregue a configuração e identifique exatamente o bloqueio que ainda precisa ser ativado ou verificado.

## 4. Entregar

Resuma o parecer, o candidato, o ambiente, as evidências e as pendências, reportando bloqueios e lacunas no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Informe se a integração do CI foi preparada ou verificada. A revisão pode ser executada sob demanda com as mesmas regras de decisão. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se os testes passaram no commit anterior, mas o candidato atual altera uma migration, registre o parecer como pendente até obter testes da revisão atual e evidência sobre a compatibilidade da migration. O CI bloqueia a implantação desse candidato até os critérios obrigatórios serem satisfeitos.

## Skills relacionadas

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para acompanhar o desempenho de entrega no longo prazo.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) para a prontidão operacional de um serviço.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
