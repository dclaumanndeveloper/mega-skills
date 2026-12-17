---
name: projection-mapping-and-immersive-visuals
description: "Use when designing projection mapping for facades, objects or immersive rooms, simulating projector coverage, warping surfaces and blending multiple projectors. Use para criar video mapping, projeção mapeada e ambientes imersivos, calcular cobertura, corrigir geometria e calibrar sobreposições entre projetores."
---

# Video mapping e projeções imersivas

Para produzir um Dome Master hemisférico para planetários, use [fulldome-and-planetarium-production](../fulldome-and-planetarium-production/SKILL.md).

## Parte 1 — Análise e planejamento

1. Reúna plantas, fotos, medidas, materiais, luz ambiente, pontos de observação, duração, projetores, lentes, saídas de vídeo e versões dos programas. Mapeie obstruções, circulação do público e áreas onde a projeção deve ser bloqueada.
2. Reconstrua a superfície em escala a partir de malha, levantamento ou fotogrametria. Confira uma medida independente. Identifique faces, quinas e pontos de controle por ID. Registre incertezas e mantenha uma cópia da geometria original.
3. Para cada projetor, estime a razão de projeção pela distância da lente dividida pela largura da imagem no plano de referência. Mapeie os pixels ativos de cada projetor sobre uma malha comum. Calcule a cobertura pela união das áreas projetadas. Para cada projetor e eixo local da superfície, estime pixels por metro pelo espaçamento da grade mapeada. Informe as extensões exclusivas por eixo e as densidades locais separadas nas regiões compartilhadas. Conte a cobertura comum uma vez, sem somar densidades. Informe uma resolução única apenas para uma grade de saída definida.
4. Estime a iluminância média em lux dividindo o fluxo útil em lúmens pela área iluminada em m². Documente perdas e hipóteses. Planeje medir uniformidade e contraste com a iluminação real. Defina tolerâncias de alinhamento, atraso e reprodução com a equipe.
5. Organize a narrativa por superfície e cena. Registre `ID | região | ação | deixa | duração | saída | alternativa`. Defina o ponto de vista da ilusão de perspectiva e confira o que o restante da plateia verá.

Em **modo somente leitura**, preserve projetos e equipamentos. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Posicione câmeras virtuais equivalentes aos projetores. Simule grades numeradas, sombras, lacunas e interseções. Crie animações 2D com máscaras e sequências 3D alinhadas ao relevo. Confira a prévia de vários pontos da plateia antes da montagem.
2. Configure a ferramenta disponível. No TouchDesigner, associe a malha aos pontos de calibração no CamSchnappr. No Resolume Arena, roteie recortes em Advanced Output. No MadMapper, mapeie superfícies para as saídas. Registre onde cada correção ocorre para evitar aplicá-la duas vezes.
3. No local autorizado, isole cada saída, ajuste foco e posição óptica e alinhe a grade aos marcos físicos. Use quatro cantos em superfícies planas e deformação por malha em formas irregulares. Meça o erro em pontos independentes e mascare áreas excluídas.
4. Iguale cor e brilho, ajuste a fusão das bordas sobrepostas e confira níveis de preto com padrões escuros, cinza e branco. Reavalie em movimento e sob a luz do espetáculo. Salve um perfil por projetor.
5. Sincronize música e luz por timecode ou deixas. Mapeie sensores a ações com limites e intervalo entre disparos. Teste perda do relógio ou sensor, cena de reserva e retomada manual. Não acione saídas físicas sem autorização.
6. Exporte arquivos por saída com resolução nativa, taxa de quadros e codec compatíveis com o servidor. Reabra o projeto, reproduza um ciclo completo e meça emendas, deriva, quadros perdidos e latência. Compare com as tolerâncias e registre testes presenciais pendentes.

## Entrega

Entregue modelo, mapa de cobertura, cálculos, prévia, projeto editável, mídias, máscaras, perfis e roteiro de operação e restauração. Diferencie estimativas, simulações e medições locais. Liste artefatos indisponíveis.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique ambos os arquivos.

### Exemplo

Se uma linha se duplicar na junção de dois projetores, realinhe as grades isoladas antes de ajustar a luminosidade da sobreposição.

## Skills relacionadas

- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [multicamera-concert-and-show-production](../multicamera-concert-and-show-production/SKILL.md)
- [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
