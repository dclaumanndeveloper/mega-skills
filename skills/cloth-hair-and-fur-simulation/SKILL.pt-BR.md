---
name: cloth-hair-and-fur-simulation
description: "Use when simulating cloth, hair and fur on animated 3D characters, grooming strands, fixing garment collisions or baking dynamics caches. Use para simulação física de roupas, cabelos e pelos em personagens 3D, criação de mechas, correção de atravessamentos e gravação de caches."
---

# Simulação física de roupas, cabelos e pelos

## Parte 1 — Análise e planejamento

1. Reúna personagem, animação aprovada, figurino, referências de movimento, câmera e destino. Preserve originais. Confirme unidades, escala, gravidade, taxa de quadros, pose inicial, intervalo e quadros de preparação antes da ação.
2. Classifique cada tecido por massa por área, elasticidade, resistência à flexão e ao cisalhamento, amortecimento, atrito e espessura. Para cabelos e pelos, mapeie direção de crescimento, comprimento, densidade, agrupamento, curvatura e rigidez da raiz à ponta. Registre valores estimados.
3. Mapeie `peça ou região | fixação | superfícies de contato | movimento crítico | tolerância | teste`. Inclua camadas de roupa, ombros, pescoço, mãos, acessórios e ambiente. Identifique interseções iniciais e mudanças abruptas na animação.
4. Escolha simulação pré-calculada ou em tempo real. Verifique recursos da versão instalada de Blender, Houdini ou Unreal Engine. Estime tempo por quadro, memória e espaço de cache em um trecho com giro rápido, contato e repouso.

Em **modo somente leitura**, entregue plano e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere a cena, execute simulações ou grave caches.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Em cópia versionada, prepare uma malha de simulação regular e colisores simplificados que acompanhem o corpo. Confira normais, escala e folgas. Vincule a malha de renderização à simulada e teste se a deformação do esqueleto é aplicada uma única vez.
2. Configure costuras, pesos de fixação e regiões livres. Ajuste queda e dobras com gravidade antes de ativar vento e movimento corporal. Ative colisões entre camadas e autocolisão onde necessário. Ajuste margens em função da escala para evitar tanto penetração quanto tecido flutuante.
3. Crie curvas-guia presas à superfície deformada. Penteie por região e varie comprimento, agrupamento e rigidez. Simule as guias e interpole os fios de renderização. Confira raízes, pontas e fios interpolados junto ao rosto e à gola.
4. Reproduza a preparação e o trecho crítico. Para atravessamentos rápidos, revise colisores e aumente subpassos. Para alongamento excessivo, revise restrições e iterações. Altere um parâmetro por vez e compare profundidade de penetração, deriva das raízes, alongamento e custo por quadro.
5. No Blender, confira Cloth, Collision e o método de dinâmica das guias disponível. No Houdini, confira restrições Vellum e cache em disco. No Unreal, valide Chaos Cloth, Groom e vinculação à malha esquelética. Teste no destino e reduza guias ou resolução por nível de detalhe sem perder a silhueta.
6. Grave o cache com versão da cena, topologia, animação, parâmetros, sementes, taxa e intervalo. Invalide caches afetados por mudanças. Reabra a cena, compare a reprodução com a prévia e inspecione cortes, quadros ausentes, tremores e contatos em velocidade normal e quadro a quadro.

## Entrega

Entregue cena editável, guias, mapas de fixação, caches aplicáveis, prévia e medições por trecho. Registre ferramentas, versões, parâmetros, limitações e testes pendentes. Se faltar o simulador, forneça o plano de configuração e identifique saídas não geradas.

### Exemplo

No Blender 4.3.2, solte uma grade horizontal de 1 m com 11 × 11 vértices a 0,5 m sobre um piso de 4 m em Z = 0. Use Cloth com qualidade 6 e Collision no piso. Registre o menor Z mundial dos vértices avaliados nos quadros 1 a 48 a 24 fps. Confirme que a grade cai e permanece acima do piso. Repita sem colisão do tecido em nova cena para confirmar que o teste detecta a passagem pelo piso.

Para medir o custo da renderização 3D, distribuir quadros ou retomar lotes interrompidos, use [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md).

## Skills relacionadas

- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
