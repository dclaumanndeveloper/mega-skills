---
name: accessible-web-media-player
description: "Use when building an accessible web audio or video player with keyboard controls, tracks, and playback recovery. Use para implementar players web acessíveis com teclado, faixas e recuperação de reprodução."
---

# Players web acessíveis de áudio e vídeo

## Parte 1 — Leitura e planejamento

Inventarie fontes, navegadores, faixas de legenda, descrição e áudio, controles e critérios de recuperação. Defina estados de carregamento, buffering, pausa, fim e erro. Em modo somente leitura, entregue o plano de interação e faixas.

## Parte 2 — Implementação e validação

1. Prefira controles nativos quando suficientes. Em controles personalizados, rotule reprodução e pausa, posição, volume, velocidade, tela cheia e seleção de faixas. Garanta teclado, foco visível e anúncios para mudanças relevantes. Preserve os atalhos da página.
2. Derive o estado da interface dos eventos de mídia. Trate reprodução rejeitada, interrupções de rede e faixas indisponíveis. Preserve a posição ao trocar fontes compatíveis. Facilite selecionar legendas e áudio e ofereça transcrição ou descrição quando disponível no projeto.
3. Teste com teclado, toque e tecnologia assistiva. Cubra autoplay bloqueado, troca de faixa, avanço, entrada e saída de tela cheia, buffering e recuperação após falha de rede. Entregue a implementação, a matriz testada e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Reproduza um vídeo por teclado, ative as legendas, troque a faixa de áudio e confirme a recuperação após uma interrupção de rede.

- [accessible-media-production](../accessible-media-production/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre pendências.
