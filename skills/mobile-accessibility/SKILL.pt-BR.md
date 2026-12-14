---
name: mobile-accessibility
description: "Use when auditing or fixing accessibility in native or cross-platform mobile apps with VoiceOver, TalkBack, dynamic type, touch targets, and mobile accessibility testing. Use para auditar ou corrigir acessibilidade em apps móveis nativos ou multiplataforma com VoiceOver, TalkBack, texto dinâmico, alvos de toque e testes de acessibilidade móvel."
---

# Acessibilidade em apps móveis

Esta skill trata de **acessibilidade em iOS e Android**. Acessibilidade de páginas web (WCAG) fica em `../accessibility-audit-and-remediation/SKILL.md`, desenvolvimento nativo em `../native-ios-android-development/SKILL.md`, testes de ponta a ponta em `../mobile-end-to-end-testing/SKILL.md` e React Native em `../react-native-expo-performance/SKILL.md`. Conclusões de conformidade dependem de verificação humana com tecnologias assistivas.

## Parte 1 — Leitura e diagnóstico

1. Defina o escopo: plataformas e versões, telas e fluxos principais (cadastro, compra, pagamento) e o padrão adotado (por exemplo, WCAG 2.2 aplicado a mobile, diretrizes da Apple e do Google).
2. Verifique com leitores de tela, no dispositivo real: VoiceOver no iOS e TalkBack no Android. Cheque se cada elemento interativo tem nome, função e estado anunciados, se a ordem de leitura é lógica, se mudanças dinâmicas são anunciadas e se agrupamentos e cabeçalhos ajudam a navegar.
3. Verifique a adaptação visual: texto dinâmico e ampliação de fonte sem cortar ou sobrepor, contraste, modo escuro, redução de movimento, informação que não depende só de cor e orientação.
4. Verifique a interação: alvos de toque com tamanho mínimo e espaçamento, gestos com alternativa de toque simples, foco em teclado externo e Switch Control ou Switch Access, tempo suficiente e controle de mídia automática.
5. Registre critérios aprovados, reprovados, não aplicáveis e não verificados por tela e plataforma, com evidências (captura, gravação ou transcrição do anúncio).

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o app.

## Parte 2 — Implementação e validação

1. Corrija com os recursos nativos: rótulos, dicas e papéis de acessibilidade (por exemplo, `accessibilityLabel` e traits no iOS; `contentDescription`, `semantics` e papéis no Android e Compose), agrupamento e ordem de foco, estados anunciados e ações personalizadas apenas quando necessárias.
2. Prefira componentes padrão da plataforma, que já trazem comportamento acessível, e evite substituir controles por visões customizadas sem semântica.
3. Suporte texto dinâmico com layouts flexíveis, limites mínimos de alvo de toque e alternativas aos gestos complexos.
4. Automatize o que for possível (verificações de acessibilidade em testes de interface, linters e auditorias da plataforma) e mantenha testes de regressão, sabendo que a automação cobre só parte dos problemas.
5. Repita o teste manual com VoiceOver e TalkBack nos fluxos críticos, idealmente com pessoas usuárias de tecnologias assistivas, e registre o que ainda não foi validado.

## Entrega

Entregue a matriz por tela e plataforma, as correções, os testes automatizados, as evidências das verificações manuais e as pendências, sem declarar conformidade total sem verificação humana.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um botão de ícone sem texto, adicione um rótulo descritivo, garanta o alvo de toque mínimo, teste que o TalkBack anuncia "Adicionar ao carrinho, botão" e que o VoiceOver faz o mesmo no iOS.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
