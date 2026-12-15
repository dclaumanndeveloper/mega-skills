---
name: architectural-visualization-and-interior-design
description: "Use when building 3D interiors from floor plans, dimensions or photographs, checking furniture layouts and rendering architectural walkthroughs. Use para visualização arquitetônica (ArchViz), design de interiores, modelagem de plantas baixas, distribuição de móveis e passeios virtuais."
---

# Visualização arquitetônica e design de interiores

## Parte 1 — Análise e planejamento

1. Reúna planta, fotos, medidas, usos, ocupantes, orçamento visual e estilo. Registre versão, escala, norte, unidades, níveis, pé-direito e requisitos de entrega. Preserve os arquivos originais.
2. Calibre a planta por uma cota conhecida e confira outra em eixo diferente. Compare diagonais, espessuras, vãos e alturas com fotos. Diferencie dados medidos de hipóteses. Para descrição textual, proponha dimensões ajustáveis. Registre conflitos antes de modelar.
3. Mapeie `ambiente | atividade | mobiliário | folgas | circulação | luz | restrições`. Identifique áreas de abertura de portas, gavetas e janelas. Planeje trajetos entre acessos e zonas de uso. Documente critérios de acessibilidade fornecidos e medidas pendentes.
4. Escolha referências, materiais, paleta e variantes de decoração. Para luz natural, confirme orientação, local, período e obstruções ou declare iluminação ilustrativa. Defina enquadramentos comparáveis para as variantes.

Em **modo somente leitura**, entregue análise e achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não modifique a cena, execute o piloto ou inicie renderizações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia. No Blender ou SketchUp, modele pisos, paredes, portas, janelas e escadas por nível. Para IFC, confira unidades, pavimentos, identificadores e aberturas antes e depois da importação. Registre perdas semânticas na conversão para malha.
2. Gere alternativas de mobiliário por zonas e prioridades, com dimensões reais e sementes registradas. Exclua áreas de abertura e teste sobreposições. Valide percursos contínuos com a largura solicitada e portas em uso. Para móveis girados ou plantas irregulares, verifique polígonos e volumes reais.
3. Organize objetos em coleções ou componentes reutilizáveis. Configure materiais PBR com escala de textura, rugosidade, normais e reflexão coerentes. Compare variações mantendo câmeras e exposição constantes.
4. Configure sol, céu e luminárias. Confira sombras, reflexos, vazamentos de luz e janelas estouradas em vistas diurnas e noturnas. No Unreal, valide escala, materiais, colisores e iluminação após a transferência.
5. Renderize vistas de apresentação e planta superior. Para passeios, anime câmera e portas em 3D. Teste curvas, passagem por vãos, altura dos olhos, planos de corte e continuidade. Reproduza a exportação e confira duração, resolução e movimento.
6. Compare as medidas finais com as cotas de referência e registre desvios e conflitos por ambiente. Separe o estudo visual da documentação executiva e não declare conformidade normativa sem avaliação apropriada.

## Entrega

Entregue cena editável, planta de mobiliário, variantes, imagens ou vídeo solicitados, premissas e verificações. Informe formatos e ferramentas não testados. Se faltar renderizador, identifique as saídas pendentes.

### Exemplo

No editor de texto do Blender 4.3.2, execute `scripts/room_pilot.py` e selecione ArchViz pilot. Reproduza os quadros 1–25. O estudo usa uma sala de 5 × 4 m, três volumes de móveis, faixa de circulação de 0,90 m e reserva retangular conservadora para a porta. As medidas são ilustrativas. A prévia inclui cores e câmera adicionais.

Para criar e validar materiais PBR reutilizáveis e seus mapas, use [pbr-material-and-texture-authoring](../pbr-material-and-texture-authoring/SKILL.md).

Para transformar a intenção do plano em trajetórias, foco e controles de câmera 3D, use [virtual-camera-and-cinematic-direction](../virtual-camera-and-cinematic-direction/SKILL.md).

Para planejar as fontes de luz da cena 3D e conferir a continuidade entre planos, use [cinematic-lighting-and-light-direction](../cinematic-lighting-and-light-direction/SKILL.md).

## Skills relacionadas

- [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md)
- [photogrammetry-and-3d-reconstruction](../photogrammetry-and-3d-reconstruction/SKILL.md)
- [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
