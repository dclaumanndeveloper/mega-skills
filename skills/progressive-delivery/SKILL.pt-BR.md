---
name: progressive-delivery
description: Use when preparing or executing authorized canary or blue-green releases on Hostinger VPS, Vercel, or a compatible deployment platform. Use também para planejar ou executar entregas progressivas canário ou blue-green e reversões seguras.
---

# Implantação progressiva

Valide uma nova versão com tráfego limitado ou em um ambiente paralelo antes de transferir todo o tráfego. Use os mecanismos de roteamento e recuperação suportados pelo projeto.

## 1. Preparar a implantação

- Identifique ambiente, domínio, revisão, artefato, versão estável, mecanismo de roteamento e dependências compartilhadas. Use [release-readiness-review](../release-readiness-review/SKILL.md) para verificar o candidato.
- Confirme suporte da plataforma, plano e configuração efetiva. Em Hostinger VPS, use o proxy ou balanceador homologado e consulte [hostinger-auto-deploy](../hostinger-auto-deploy/SKILL.md). Na Vercel, consulte [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md) e confirme se o projeto oferece divisão de tráfego ou apenas preparação e promoção. Se não houver divisão verificável, use blue-green quando suportado ou informe a limitação.
- Verifique compatibilidade entre versões para migrations, eventos, sessões, caches e jobs. Planeje expansão e contração do esquema quando necessário. Garanta que jobs e consumidores com efeitos não sejam duplicados pela coexistência das versões.
- Defina etapas, duração mínima, amostra mínima, métricas, limites, responsáveis e condições de promoção, pausa e reversão. Compare o candidato com a versão estável no mesmo período quando possível. Autorize mudanças de tráfego e ações automáticas dentro de limites definidos.

## 2. Executar canário ou blue-green

| Modo | Procedimento |
| --- | --- |
| Canário | Valide o candidato sem tráfego público, dirija uma fração autorizada a ele e confirme a distribuição observada. Amplie em etapas somente após cada janela atender aos critérios. Preserve afinidade de sessão quando o aplicativo exigir. |
| Blue-green | Prepare o ambiente inativo com a mesma configuração operacional pertinente. Verifique saúde, dependências e fluxos críticos. Troque a rota de produção pelo mecanismo da plataforma e drene conexões conforme necessário. Mantenha o ambiente anterior disponível durante a janela de reversão. |

- Serialize operações no mesmo destino. Confirme o artefato e o estado do roteamento antes e depois de cada mudança. Se a ação retornar resultado indeterminado, consulte o estado antes de repetir.
- Monitore latência, erros, saturação e sucesso do fluxo principal por versão. Inclua atraso de filas e efeitos no banco quando aplicável. Em amostra insuficiente ou perda de telemetria, pause a progressão e registre o motivo.

## 3. Verificar e recuperar

- Em degradação que exceda os limites, interrompa a ampliação. Se a reversão estiver autorizada e a versão anterior estiver compatível, restaure o roteamento, confirme a revisão servida e valide recuperação. Se houve mudanças incompatíveis nos dados, siga o plano acordado e consulte [incident-response](../incident-response/SKILL.md) e [backup-and-recovery](../backup-and-recovery/SKILL.md).
- Teste em ambiente autorizado um avanço, uma pausa e uma reversão, conforme o suporte disponível. Verifique domínio, TLS, saúde, versão servida e estado dos gatilhos de deploy depois da troca.
- Entregue configuração e relatório com versões, etapas, distribuição observada, métricas por janela, decisões, ações executadas e pendências. Se o provedor ou acesso impedir validação, identifique o mecanismo que ficou sem teste. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o projeto autorizar um canário de 5%, confirme a fração observada e aguarde a amostra combinada. Se o erro subir acima do limite, pause e verifique se a versão estável pode receber todo o tráfego. Em blue-green, teste a versão nova pelo endpoint protegido antes da troca e mantenha a versão anterior disponível até concluir a verificação.

## Skills relacionadas

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para medir a taxa de falha e a recuperação das mudanças.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
