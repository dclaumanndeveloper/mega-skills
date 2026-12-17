---
name: video-color-correction-and-grading
description: "Use when correcting exposure and color continuity across video shots or applying a creative grade. Use ao corrigir cor entre planos e criar ou validar um estilo visual para vídeo."
---

# Correção de cor e continuidade visual em vídeos

Para simular daltonismo e corrigir informações que dependem da cor, use [color-vision-accessibility-remediation](../color-vision-accessibility-remediation/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Identifique o material de origem, perfis de câmera, espaço de cor, curva de transferência e formato de entrega. Confira metadados e configurações da linha do tempo. Registre ambiguidades antes de atribuir um perfil à imagem.
2. Revise os planos em sequência com waveform, parade RGB e vectorscope quando disponíveis. Localize diferenças de exposição, balanço de branco, contraste, saturação e tons de pele. Escolha planos de referência por cena e identifique mudanças de iluminação intencionais.
3. Defina a referência criativa e os critérios de aceite para continuidade, legibilidade em sombras e altas luzes e preservação de cores relevantes. Em pedidos de auditoria, entregue os achados com marcações de tempo.

## Parte 2 — Produção e validação

1. Preserve o material original e configure o gerenciamento de cor conforme os perfis confirmados. Confira as transformações de entrada e saída para evitar conversões duplicadas. Em fontes mistas, valide uma amostra de cada câmera ou perfil.
2. Corrija exposição e balanço de branco por plano e iguale planos adjacentes conforme a iluminação da cena. Use os instrumentos de medição e a reprodução dos cortes. Preserve diferenças motivadas pela narrativa e registre perdas já presentes na fonte.
3. Aplique o estilo visual em correções ajustáveis. Revise contraste, saturação, pele e cores de referência antes de replicar o tratamento. Confira planos extremos e ajuste exceções sem perder a coerência da sequência.
4. Exporte com os parâmetros de cor e metadados exigidos pelo destino. Reabra o arquivo exportado e confira cortes, sombras, altas luzes, tons de pele e consistência com a linha do tempo. Se houver versões SDR e HDR no escopo, valide cada uma no ambiente de reprodução apropriado.
5. Entregue a versão final, os parâmetros de cor do projeto e da exportação e as evidências de revisão. Registre limitações de fonte, monitor ou reprodução.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma entrevista gravada em duas câmeras, corrija exposição e balanço de branco para igualar os planos, aplique o estilo visual escolhido e confira o resultado nos monitores de forma de onda.

## Referência e skills relacionadas

- [Magnific](https://www.magnific.com/) para a referência de finalização de vídeo.
- [professional-video-editing](../professional-video-editing/SKILL.md) para montagem e revisão dos planos.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) para conferir a exportação no destino.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
