---
name: phishing-defense-and-reporting
description: "Use when reducing the impact of phishing and social-engineering emails: mail filtering and link protection, a report-phishing button, triage of reported messages, response to a clicked link or entered credentials, and awareness exercises (e.g. employees keep clicking suspicious links, what to do when someone entered a password, set up a phishing report channel). Use para reduzir o impacto de e-mails de phishing e engenharia social: filtragem de e-mail e proteção de links, botão de denúncia, triagem das mensagens reportadas, resposta a clique em link ou credencial digitada e exercícios de conscientização (p. ex.: funcionários clicam em links suspeitos, o que fazer quando alguém digitou a senha, criar um canal para reportar phishing)."
---

# Defesa contra phishing e canal de denúncia

## Parte 1 — Leitura e diagnóstico

1. Leia a configuração de e-mail e de acesso: filtros e quarentena, autenticação do domínio, regras de links e anexos, MFA, política de senhas, navegadores gerenciados e como os usuários reportam mensagens suspeitas. Identifique quem recebe as denúncias e em quanto tempo responde.
2. Levante o histórico: mensagens reportadas, cliques e credenciais comprometidas por phishing, contas de alto risco (financeiro, administradores, suporte) e os tipos de ataque mais vistos, como credenciais, anexos maliciosos, fraude de fatura e personificação de executivos.
3. Verifique as camadas de defesa: autenticação do domínio (SPF, DKIM, DMARC), proteção contra personificação, reescrita ou análise de links, isolamento de anexos, MFA resistente a phishing, limites de privilégio e capacidade de remover uma mensagem de todas as caixas.
4. Entregue o diagnóstico com evidências, as lacunas por camada, a prioridade e os critérios de aceite. Em pedidos de auditoria, encerre com o relatório.

## Parte 2 — Implementação e validação

1. Reforce as barreiras técnicas antes de depender do comportamento das pessoas: aplique DMARC conforme [email-domain-authentication](../email-domain-authentication/SKILL.md), proteja contra personificação de domínios e de executivos, analise links e anexos em ambiente isolado e exija MFA resistente a phishing nas contas privilegiadas, conforme [authentication-and-session-management](../authentication-and-session-management/SKILL.md).
2. Ofereça um jeito simples de reportar: um botão no cliente de e-mail ou um endereço dedicado, com confirmação ao usuário. Defina o responsável, o prazo de resposta e o fluxo de triagem: classificar (malicioso, spam, legítimo), extrair indicadores, buscar e remover a mensagem das demais caixas e bloquear o remetente e os links.
3. Prepare a resposta a quem clicou ou digitou credenciais: revogar sessões e redefinir a senha, revisar atividade e regras de caixa de entrada criadas, verificar fatores de MFA acrescentados e, se houver indício de comprometimento, acionar [incident-response](../incident-response/SKILL.md). Para fraude financeira, inclua o contato imediato com o banco e a validação por outro canal.
4. Conduza exercícios de conscientização com autorização formal, aviso à liderança e regras claras: sem pegadinhas humilhantes, sem coletar senhas reais, mensagens alinhadas ao que a organização recebe de verdade e treinamento curto logo após o clique. Meça a taxa de denúncia, e não só a de clique, e o tempo até a remoção.
5. Teste as defesas com mensagens inofensivas e autorizadas: confirme que o filtro, a reescrita de links, o botão de denúncia, a remoção em massa e a revogação de sessões funcionam de ponta a ponta e que a mensagem reportada chega à triagem com os cabeçalhos preservados.
6. Entregue as configurações, o fluxo de denúncia e triagem, o roteiro de resposta, o plano dos exercícios, as métricas acompanhadas (denúncias, tempo de remoção, contas comprometidas) e as limitações verificadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se funcionários clicam em links de falsas faturas, imponha DMARC e a análise de links, instale um botão de denúncia que encaminha a mensagem à triagem, remova a mensagem de todas as caixas em minutos, revogue as sessões de quem clicou e meça nos exercícios o aumento das denúncias.

## Skills relacionadas

- [email-domain-authentication](../email-domain-authentication/SKILL.md) para SPF, DKIM e DMARC.
- [authentication-and-session-management](../authentication-and-session-management/SKILL.md) para MFA e revogação de sessões.
- [incident-response](../incident-response/SKILL.md) para conduzir um comprometimento confirmado.
- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) para limitar o alcance de uma credencial roubada.
- [threat-hunting-and-attack-coverage](../threat-hunting-and-attack-coverage/SKILL.md) para procurar atividade posterior ao phishing.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
