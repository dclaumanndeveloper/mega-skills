---
name: privacy-rights-and-consent-management
description: "Use when implementing or auditing data subject requests (access, correction, portability, erasure) and consent records for personal data under LGPD, GDPR, or similar laws. Use para implementar ou auditar pedidos de titulares (acesso, correção, portabilidade, eliminação) e o registro e a revogação de consentimento."
---

# Direitos do titular e gestão de consentimento

## Parte 1 — Leitura e diagnóstico

1. Mapeie onde há dados pessoais de um titular: bancos, arquivos, logs, caches, índices de busca, analytics, e-mail, backups e fornecedores que tratam dados em nome do projeto. Use `../data-lineage-catalog/SKILL.md` quando houver catálogo. Identifique o identificador que liga os registros do mesmo titular e onde ele falta ou diverge.
2. Levante os fluxos atuais de pedido: canal de entrada, verificação de identidade, prazo, responsável e registro do atendimento. Para consentimento, registre finalidade, texto e versão apresentados, data, origem, base legal quando definida pelo responsável jurídico e o caminho de revogação.
3. Compare o que cada sistema faz ao receber uma revogação ou um pedido de eliminação: se o efeito chega a réplicas, derivados, filas, exportações, processadores externos e ao treinamento ou à memória de modelos. Identifique obrigações de guarda que impedem a eliminação e as categorias a reter com motivo e prazo.

Em **modo somente leitura**, entregue a matriz `direito ou finalidade | sistemas com dados | ação por sistema | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Questões de base legal e de prazos legais vão ao responsável jurídico; esta skill não substitui aconselhamento jurídico.

## Parte 2 — Implementação e validação

1. Modele o pedido como entidade com tipo, titular verificado, estado, prazo, responsável e histórico. Verifique a identidade antes de entregar ou apagar dados e use a menor evidência necessária. Recuse ou limite pedidos de terceiros sem autorização verificável.
2. Para acesso e portabilidade, monte o pacote a partir das fontes oficiais, em formato estruturado e legível por máquina. Exclua dados de outros titulares e segredos e entregue por canal autenticado e com expiração, aplicando `../data-loss-prevention/SKILL.md` às exportações.
3. Para correção e eliminação, propague a operação a todos os sistemas mapeados e aos processadores, e guarde um registro de execução sem os dados eliminados. Respeite obrigações de guarda e use `../data-retention-lifecycle/SKILL.md` para exclusão em lote e para cópias que expiram. Impeça que restaurações de backup e reprocessamentos reintroduzam dados eliminados.
4. Registre o consentimento como evento versionado e imutável, por finalidade, e aplique-o no ponto de uso, inclusive em analytics, comunicações e compartilhamentos. A revogação deve valer para novas operações imediatamente e alcançar filas e trabalhos já reservados. Mantenha a prova de consentimento anterior conforme a política definida.
5. Valide com titulares sintéticos em ambiente isolado. Cubra pedido duplicado, identidade não verificada, titular com dados em vários sistemas, obrigação de guarda ativa, revogação durante um processamento, restauração de backup e prazo vencendo. Confirme que o titular deixou de aparecer nos sistemas, nos exports e nas buscas, e que registros retidos têm motivo registrado.

## Entrega

Entregue o fluxo de pedidos, a matriz de sistemas, o modelo de registro de consentimento, as evidências dos testes e o plano de implantação e reversão. Registre sistemas, processadores e fluxos ainda não verificados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um pedido de eliminação, verifique a identidade, apague ou anonimize o titular no banco principal, no índice de busca e no analytics, solicite a eliminação ao processador de e-mail e registre a retenção de notas fiscais com o prazo. Teste que uma restauração de backup reaplica a eliminação antes de reabrir as consultas.

Consulte `../security-audit-logging/SKILL.md` para trilhas de auditoria e `../ai-agent-memory-governance/SKILL.md` para memória de agentes. ## Skills relacionadas

- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) para avaliar o impacto à privacidade antes de construir.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
