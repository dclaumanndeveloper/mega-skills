---
name: visual-regression-testing
description: "Use when detecting visual regressions across full pages and user journeys with reproducible screenshots, reviewed baselines, and CI evidence. Use para detectar regressões visuais em páginas e jornadas com capturas reproduzíveis, referências aprovadas e evidências no CI."
---

# Testes de regressão visual

## Parte 1 — Leitura e planejamento

1. Escolha páginas críticas e pontos de verificação das jornadas. Defina larguras representativas e estados relevantes, como conteúdo carregado, vazio, erro, sobreposição e conteúdo expandido. Registre rotas, dados de teste, versões de navegador, temas, idiomas e mudanças esperadas.
2. Defina uma referência por configuração relevante e combine quem revisa diferenças intencionais. Calibre a tolerância com defeitos representativos e documente máscaras pontuais. Mantenha elementos importantes visíveis, inclusive ações principais e mensagens de estado.
3. Reutilize [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) para navegação e verificações funcionais. Use [design-system-and-component-library](../design-system-and-component-library/SKILL.md) para capturas de componentes. Em revisão somente leitura, entregue o plano de cobertura e as lacunas.

## Parte 2 — Implementação e validação

1. Capture em ambiente com versões fixadas, dados sintéticos, fontes estáveis, idioma e fuso explícitos e animações controladas. Aguarde sinais observáveis de prontidão, incluindo fontes e dados. Identifique as referências por cenário e configuração.
2. Compare os resultados do CI com referências aprovadas. Anexe referência, captura atual e imagem das diferenças às falhas, com cenário e largura afetados. Informe referências ausentes separadamente. Preserve credenciais e dados pessoais fora dos artefatos.
3. Exija revisão para alterações de referência. Registre por que cada mudança é intencional e atualize somente as referências aprovadas. Investigue variações não determinísticas antes de ajustar a tolerância ou mascarar conteúdo.
4. Valide uma execução estável e introduza uma regressão de layout em uma alteração isolada de teste. Confirme que a diferença mostra a região afetada e que o check falha. Reverta a alteração de teste e confirme que a suíte passa sem atualizar as referências.
5. Entregue as jornadas e estados cobertos, a configuração de captura e comparação, as evidências do CI, o procedimento de aprovação de referências e as lacunas conhecidas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Capture o checkout antes e depois de aplicar um cupom de teste em larguras de desktop e celular. Confirme que um botão de compra coberto gera uma diferença e que um redesenho intencional exige aprovação da referência atualizada.

Em instalação parcial, use as verificações equivalentes do projeto e registre as pendências.
