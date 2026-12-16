---
name: interactive-branching-storytelling
description: "Use when writing interactive fiction or building browser-based branching stories with persistent choices, conditional scenes and multiple endings. Use para criar narrativas interativas ramificadas em texto, áudio ou vídeo com escolhas do público, memória, retomada de progresso e finais alternativos."
---

# Narrativas interativas com escolhas e finais alternativos

## Parte 1 — Análise e planejamento

1. Parta de um tema ou material autorizado. Se houver apenas um tema, proponha universo original, público, conflito, personagens, duração por percurso e mídias. Explicite as premissas e defina o que o público pode decidir.
2. Desenhe o mapa de cenas com início, bifurcações, reencontros e finais. Registre `cena | escolha | condição | efeito | destino | consequência percebida`. Para cada final, descreva as decisões que o tornam possível. Diferencie escolhas de expressão das que mudam o desfecho.
3. Defina variáveis com tipo, valor inicial e domínio limitado para fatos descobertos, relações e recursos. Separe o conhecimento do público do de cada personagem. Nas cenas compartilhadas, confira se as falas respeitam os caminhos anteriores.
4. Escreva o roteiro por cena com IDs estáveis, diálogos, ações, pistas e opções distinguíveis. Planeje pontos de decisão, transições, legendas e alternativa textual para cada mídia. Marque contradições, condições impossíveis e repetições sem saída.

Em **modo somente leitura**, grave apenas relatórios. Não altere o projeto, gere mídia ou modifique o progresso. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Gere JSON versionado com `start`, `initialState` e `scenes`. Cada cena contém ID, texto, referências de mídia, indicador de final e escolhas com ID, rótulo, condições, efeitos e destino. Valide IDs únicos, referências, tipos e limites. Use operações declarativas permitidas, sem executar código vindo do conteúdo.
2. Implemente uma função de transição compartilhada pela interface e pelos testes. Revalide a escolha no estado atual, aplique os efeitos uma única vez e avance de forma atômica. Inclua no estado todo fato que influencia decisões futuras.
3. Monte a experiência em HTML responsivo com botões acessíveis por teclado, foco na nova cena e controles de pausa e repetição. Produza os trechos de áudio e vídeo solicitados com vozes autorizadas e animações originais. Interrompa a mídia anterior ao mudar de cena. Se faltar um recurso, mantenha as opções disponíveis em texto e registre a pendência.
4. Salve localmente ID e versão da história, cena, estado e histórico após cada escolha. Valide os dados ao retomar. Ofereça reinício explícito e, se o armazenamento falhar, mantenha a sessão em memória e avise. Preserve salvamentos incompatíveis até migração ou descarte autorizado.
5. Automatize a busca a partir do início por pares de cena e estado relevantes, sem incluir histórico ilimitado na chave. Registre um caminho por final. Detecte escolhas nunca habilitadas, destinos ausentes, cenas inacessíveis e estados sem opções fora dos finais. Percorra o grafo ao contrário desde os finais para localizar estados sem rota de saída.
6. Teste condições verdadeiras e falsas, efeitos após reencontros, clique duplo, recarga, retomada, reinício e mídia ausente. Compare a continuação após restaurar com a execução ininterrupta. Se a busca atingir o limite de estados, informe a cobertura parcial e diferencie caminhos não explorados dos comprovadamente inacessíveis.

## Entrega

Entregue o HTML com recursos e instruções de execução, JSON editável, testes e mapa de decisões. Gere roteiro e relatório de validação em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, cobertura, evidências, severidade, ações e limites. Confira referências, arquivos e legibilidade. Informe falhas de geração e testes pendentes.

### Exemplo

Dois caminhos levam à biblioteca, mas só quem encontrou o diário pode reconhecer uma assinatura. Teste as duas chegadas e confirme que retomar a história mantém essa diferença até o final.

## Skills relacionadas

- [audio-drama-and-fiction-production](../audio-drama-and-fiction-production/SKILL.md)
- [interactive-stories-production](../interactive-stories-production/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
