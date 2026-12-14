---
name: ransomware-readiness-and-response
description: "Use when preparing for or responding to ransomware: reducing the attack paths, immutable and isolated backups, containment steps, decisions under extortion, restoring in a clean order and verifying the environment is no longer compromised (e.g. files are encrypted, ransom note, are our backups safe from ransomware, how fast can we restore). Use para preparar-se para ransomware ou responder a um ataque: reduzir os caminhos de ataque, backups imutáveis e isolados, contenção, decisões diante da extorsão, restauração em ordem limpa e verificação de que o ambiente deixou de estar comprometido (p. ex.: arquivos criptografados, nota de resgate, nossos backups estão protegidos de ransomware, em quanto tempo restauramos)."
---

# Preparação e resposta a ransomware

## Parte 1 — Leitura e diagnóstico

1. Identifique os sistemas críticos, suas dependências (identidade, DNS, rede, bancos, armazenamento) e a ordem de restauração necessária. Registre o tempo máximo tolerado de indisponibilidade e a perda de dados aceitável de cada um.
2. Mapeie os caminhos de entrada e de propagação: acesso remoto exposto, credenciais de administrador compartilhadas, phishing, vulnerabilidades sem correção, contas de serviço amplas, compartilhamentos de arquivos graváveis, hipervisores e consoles de nuvem sem MFA, e confiança excessiva entre segmentos de rede.
3. Avalie os backups pela ótica do atacante: se as credenciais de backup estão fora do domínio principal, se há cópia imutável ou isolada, se o atacante com privilégios administrativos consegue apagar ou criptografar as cópias, se a restauração foi testada e quanto tempo levou, e se a retenção cobre um ataque descoberto semanas depois.
4. Entregue o diagnóstico com evidências, as lacunas priorizadas, o tempo real de restauração medido ou estimado e os critérios de aceite. Em pedidos de auditoria, encerre com o relatório.

## Parte 2 — Preparação, resposta e recuperação

1. **Prepare.** Reduza as superfícies de ataque com MFA resistente a phishing e [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md), correção das vulnerabilidades exploradas com frequência, privilégio mínimo e [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md). Mantenha backups com cópia imutável ou isolada e credenciais separadas, conforme [backup-and-recovery](../backup-and-recovery/SKILL.md), e teste a restauração dos sistemas críticos na ordem de dependência.
2. **Escreva o roteiro.** Registre quem decide, quem comunica, os contatos jurídicos, de seguro e de autoridades, o canal de comunicação fora do ambiente comprometido e as primeiras ações de contenção. Treine o roteiro com um exercício de mesa, como em [defensive-red-team](../defensive-red-team/SKILL.md).
3. **Contenha.** Ao detectar a criptografia, isole os sistemas afetados da rede sem desligá-los, quando possível, para preservar a memória e os indícios, e desative as contas e sessões usadas pelo atacante. Proteja os backups antes de qualquer outra ação e confirme que estão intactos. Preserve evidências conforme [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) e acione [incident-response](../incident-response/SKILL.md).
4. **Investigue o alcance.** Determine o ponto de entrada, as contas e os sistemas comprometidos, a presença de dados exfiltrados e a data provável do primeiro acesso, para escolher um ponto de restauração anterior a ele. Trate a exfiltração como um incidente de dados, com as obrigações legais de notificação aplicáveis.
5. **Decida sobre a extorsão** com a liderança, o jurídico e especialistas, ponderando riscos legais, a garantia limitada de recuperação, o financiamento de criminosos e as alternativas de restauração. Esta skill não recomenda nem executa pagamentos, e não faz contato com o atacante sem autorização formal.
6. **Recupere em ordem limpa.** Reconstrua a identidade e as credenciais primeiro, depois a infraestrutura e as aplicações, a partir de imagens e backups verificados e de um ponto anterior ao comprometimento. Redefina senhas, chaves e segredos, corrija o ponto de entrada e restaure os dados com validação de integridade. Mantenha monitoramento reforçado e uma segunda varredura antes de reconectar.
7. **Verifique e aprenda.** Confirme que não há persistência remanescente, com [threat-hunting-and-attack-coverage](../threat-hunting-and-attack-coverage/SKILL.md), e conduza a revisão pós-incidente com ações para as lacunas encontradas.
8. Entregue o plano ou o relatório, os tempos de restauração medidos, as evidências de contenção e recuperação, as decisões registradas com quem as tomou e as lacunas ainda abertas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um servidor de arquivos aparece criptografado, isole-o da rede sem desligá-lo, confirme que os backups imutáveis estão intactos, descubra por logs que o acesso inicial foi uma conta VPN sem MFA dez dias antes, restaure a partir de um ponto anterior a essa data depois de redefinir as credenciais e valide a integridade dos dados antes de reabrir o acesso.

## Skills relacionadas

- [backup-and-recovery](../backup-and-recovery/SKILL.md) para backups imutáveis e testes de restauração.
- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) para objetivos de recuperação e continuidade do negócio.
- [incident-response](../incident-response/SKILL.md) para a condução geral do incidente.
- [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) para a preservação de evidências.
- [phishing-defense-and-reporting](../phishing-defense-and-reporting/SKILL.md) para a principal porta de entrada.
- [data-incident-response](../data-incident-response/SKILL.md) para a exfiltração de dados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
