---
name: email-domain-authentication
description: "Use when auditing or deploying SPF, DKIM, and DMARC for authorized email senders. Use para auditar e configurar autenticação de domínios de e-mail com SPF, DKIM e DMARC."
---

# Autenticação de e-mail com SPF, DKIM e DMARC

## Parte 1 — Leitura e diagnóstico

1. Inventarie domínios e subdomínios do campo `From`, remetentes autorizados e responsáveis. Inclua e-mails transacionais, suporte, campanhas, alertas e contingência. Registre o domínio do envelope, o domínio de assinatura DKIM e o seletor por provedor.
2. Consulte registros DNS efetivos e examine `Authentication-Results` gerado pelo destinatário confiável em mensagens de teste autorizadas. Verifique se pelo menos um resultado válido de SPF ou DKIM está alinhado ao domínio do `From` conforme a política DMARC. Mapeie encaminhamentos e listas, que podem alterar os resultados.
3. Analise relatórios agregados disponíveis e classifique origens conhecidas, desconhecidas e legítimas com falha. Defina critérios de avanço, janela de observação que cubra remetentes esporádicos e limites de impacto na entrega por fluxo crítico.

Em **modo somente leitura**, entregue a matriz `fluxo | provedor | From | envelope | assinatura DKIM | resultado DMARC`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Publique um único registro SPF por domínio de envelope aplicável e autorize apenas os serviços necessários. Verifique o limite de termos que geram consultas DNS, incluindo dependências de terceiros. Configure o retorno de mensagens conforme o provedor e confirme a resolução autoritativa e recursiva.
2. Configure assinaturas DKIM alinhadas para cada provedor compatível. Na rotação, publique e valide o novo seletor antes de passar a usá-lo. Preserve o seletor anterior pelo período necessário para filas, novas tentativas e verificação das mensagens em trânsito. Proteja as chaves privadas.
3. Inicie novos domínios em monitoramento quando necessário ou preserve a proteção já ativa durante o diagnóstico. Configure relatórios agregados com acesso restrito e valide a autorização DNS para coleta externa quando exigida. Revise a política de subdomínios e trate exceções com escopo, responsável e prazo.
4. Envie mensagens controladas apenas a caixas de teste autorizadas. Valide por provedor o resultado e o alinhamento no destinatário, incluindo fluxos legítimos encaminhados quando aplicável. Use fixtures benignas para testar falhas esperadas e confirme que os fluxos críticos continuam entregues.
5. Avance para quarentena ou rejeição somente após confirmar cobertura dos remetentes e acompanhar rejeições e relatórios. Faça a transição em etapas autorizadas, conforme suporte dos destinatários. Prepare os valores DNS anteriores para reversão e considere cache, TTL e atraso dos relatórios ao avaliá-la.

## Entrega

Entregue inventário de remetentes, registros versionados, resultados sanitizados dos testes e plano de avanço, monitoramento e reversão. Registre origens não identificadas e fluxos ainda pendentes.

Consulte `../dns-and-domain-security/SKILL.md` para gestão de zonas e `../transactional-notifications-and-delivery/SKILL.md` para fluxos de envio. ## Skills relacionadas

- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) para campanhas que dependem da reputação do domínio.
- [phishing-defense-and-reporting](../phishing-defense-and-reporting/SKILL.md) para filtragem, denúncia e resposta a phishing.

Em instalação parcial, use os controles equivalentes dos provedores.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um domínio que envia e-mails por dois provedores, liste os remetentes autorizados, configure SPF e DKIM para cada um e inicie o DMARC em modo de monitoramento antes de passar para quarentena.
