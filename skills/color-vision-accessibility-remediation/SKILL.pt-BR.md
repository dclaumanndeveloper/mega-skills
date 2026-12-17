---
name: color-vision-accessibility-remediation
description: "Use when simulating color vision deficiencies, finding color-only cues and remediating palettes across images, charts, maps, interfaces and video. Use para auditar e corrigir barreiras de daltonismo, simular protanopia, deuteranopia e tritanopia e adaptar paletas e indicadores visuais."
---

# Acessibilidade visual para pessoas com daltonismo

## Parte 1 — Análise e planejamento

1. Confirme público, tarefas, dispositivos, temas, perfis de cor, identidade visual e saídas. Preserve os originais. Inventarie imagens, gráficos, mapas, estados da interface, vídeos e animações. Identifique avisos, seleções, rotas e valores cuja interpretação depende da cor.
2. Registre `ID | arquivo ou tela | estado ou intervalo | região | cores adjacentes | significado | pista alternativa`. Compare estados ativos, foco, erro e seleção. Em vídeo, inclua mudanças de fundo, sobreposições e transições. Declare a amostragem e suas lacunas.
3. Gere prévias identificadas de protanopia, deuteranopia e tritanopia com modelo documentado, como Brettel, Viénot e Mollon. Registre biblioteca, versão, parâmetros e espaço de trabalho. Verifique pares confundíveis e tarefas afetadas. Simulações são aproximações e não comprovam conformidade nem representam toda a experiência individual.
4. Avalie as [WCAG 2.2](https://www.w3.org/TR/WCAG22/#use-of-color) onde aplicáveis. Verifique uso exclusivo de cor (1.4.1) separadamente do contraste de texto (1.4.3) e de componentes e objetos gráficos essenciais (1.4.11). Registre exceções e critérios adotados fora da web.
5. Meça na saída original composta, antes da simulação. Para sRGB, linearize os canais e calcule luminância relativa e razão `(Lclara + 0,05)/(Lescura + 0,05)`. No nível AA, use 4,5:1 para texto comum, 3:1 para texto grande conforme a definição normativa e 3:1 para elementos não textuais abrangidos contra cores adjacentes. Não arredonde para aprovar. Em fundos variáveis, confira as regiões críticas.

Em **modo somente leitura**, preserve arquivos e configurações. Grave apenas relatórios e evidências incorporadas. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Trabalhe em cópias versionadas. Proponha paletas por função, teste combinações reais em cada tema e documente as substituições. Preserve a identidade visual e o significado dos dados. Quando uma cor for fixa, ajuste fundo, contorno ou rótulo.
2. Acrescente texto e ícones distintos aos estados, marcadores e estilos de linha às séries e padrões às áreas dos mapas. Atualize legendas e mantenha a ordem das escalas quantitativas. Teste se os valores e categorias continuam identificáveis sem a legenda cromática.
3. Prefira editar a camada de origem. Para mídia rasterizada, use Python e OpenCV com máscaras restritas às regiões relevantes. Confira BGR/RGB, transparência e conversões de perfil. Preserve tons de pele e áreas externas. Em vídeo, acompanhe as máscaras no tempo e verifique cintilação, sincronismo, áudio e metadados após a exportação.
4. Compare original e correção na mesma escala, estado ou quadro, com e sem cada simulação. Repita as medições na saída final. Confira rótulos após redimensionamento e compressão. Teste tarefas como identificar um erro ou seguir uma rota com a cor ocultada.
5. Quando possível, peça a pessoas com diferentes percepções cromáticas que executem tarefas sem orientação. Registre confusões sem coletar diagnósticos. Reavalie cada ID e diferencie resultados medidos, simulados, observados e pendentes.

## Entrega

Entregue os arquivos corrigidos solicitados, mapa de paletas e comparações antes e depois. Em auditoria ou revisão, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura. Identifique resultados também por texto.
Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Confira legibilidade e consistência dos dois arquivos e informe falhas.

### Exemplo

Se duas linhas se confundirem na simulação de deuteranopia, use círculos na linha contínua e triângulos na tracejada. Confira se é possível seguir cada série após o cruzamento.

## Skills relacionadas

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [video-color-correction-and-grading](../video-color-correction-and-grading/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md)
- [photosensitive-content-safety-audit](../photosensitive-content-safety-audit/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
