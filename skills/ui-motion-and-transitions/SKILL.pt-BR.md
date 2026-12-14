---
name: ui-motion-and-transitions
description: "Use when designing and implementing interruptible UI motion, feedback transitions, and reduced-motion alternatives. Use para projetar e implementar movimentos de interface interrompíveis, transições de feedback e alternativas com movimento reduzido."
---

# Animações e transições de interface

## Parte 1 — Leitura e planejamento

Identifique transições que comuniquem mudança de estado, localização ou feedback. Defina gatilhos, estados inicial e final, regras de interrupção e alternativa com movimento reduzido. Confira tokens e restrições dos dispositivos alvo. Em modo somente leitura, entregue a especificação sem alterar código.

## Parte 2 — Implementação e validação

1. Use transições CSS ou ferramentas adotadas pelo projeto. Reutilize tokens de duração e curva. Mantenha o estado da aplicação independente do término da animação e limpe efeitos ao desmontar a rota ou o componente. Prefira transformações e opacidade quando fizer sentido e meça efeitos que provoquem recálculo do layout.
2. Respeite prefers-reduced-motion e preserve o significado por texto ou mudança imediata de estado. Preserve foco e interação por teclado durante eventos rápidos, abertura e fechamento. Conteúdo oculto ou em saída não deve criar destinos de foco indevidos.
3. Teste movimento reduzido, interações repetidas, inversão no meio da transição, fechamento por teclado e desempenho em dispositivo limitado. Entregue as transições, o comportamento reduzido, as medições e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Abra e feche um painel rapidamente e confirme que Escape restaura o foco e que o modo de movimento reduzido chega ao mesmo estado utilizável.

## Skill relacionada

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre as pendências.
