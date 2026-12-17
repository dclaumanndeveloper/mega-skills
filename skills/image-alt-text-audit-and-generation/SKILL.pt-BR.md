---
name: image-alt-text-audit-and-generation
description: "Use when auditing, generating or fixing image alt text in bulk across sites, source code and CMS libraries, including multilingual alternatives and complex graphics. Use para inventariar imagens, auditar e gerar textos alternativos contextuais em lote em sites, repositórios e CMS, com OCR e revisão multilíngue."
---

# Auditoria e geração de textos alternativos em lote

## Parte 1 — Análise e planejamento

1. Delimite páginas, repositórios, coleções do CMS, idiomas, perfis de acesso e estados autorizados. Registre revisão e cobertura. Compare fontes e páginas renderizadas, incluindo carregamento tardio, componentes dinâmicos, imagens vinculadas, SVG e fundos CSS informativos.
2. Automatize a coleta por ocorrência com `ID | arquivo ou URL | seletor ou bloco | ativo | idioma | função | texto atual | nome acessível | estado`. Agrupe ativos repetidos para análise visual e preserve decisões independentes por uso. Separe ativos sem contexto conhecido.
3. Aplique os critérios pertinentes das [WCAG 2.2](https://www.w3.org/TR/WCAG22/#non-text-content), incluindo 1.1.1 e, para controles, 4.1.2. Diferencie atributo ausente, vazio intencional, descrição inadequada e redundância. Avalie o texto próximo, a legenda, o destino do link e o nome calculado do controle.
4. Classifique cada uso como informativo, decorativo, funcional ou complexo. Priorize controles sem nome e perda de informações essenciais. Encaminhe casos ambíguos, testes sensoriais e CAPTCHA para revisão específica. Não envie material privado a serviços externos sem autorização.

Em **modo somente leitura**, preserve código, arquivos e CMS. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Use IA multimodal e OCR autorizados para propor descrições no idioma da página. Confira nomes, números e texto visual contra a fonte. Não deduza identidades ou atributos sensíveis. Preserve descrições corretas e submeta incertezas a revisão humana.
2. Em imagens informativas, comunique o significado relevante. Em elementos `img` decorativos, use `alt=""`. Se a imagem for o único conteúdo de um link ou botão, garanta que o nome acessível expresse a ação ou o destino sem duplicar rótulos existentes.
3. Para gráficos e infográficos, forneça identificação breve e descrição expandida ou tabela acessível próxima e referenciada. Verifique unidades, tendências e valores. Transfira informação exclusiva de fundos CSS para conteúdo semântico. Verifique nomes de SVG informativos na árvore de acessibilidade.
4. Gere uma prévia por lote com valor anterior, proposta, justificativa e idioma. Use analisadores próprios para HTML, JSX, TSX, Vue e Markdown. Preserve expressões, escape caracteres e edite as fontes de tradução. Em componentes compartilhados, passe o texto por ocorrência.
5. Em WordPress ou CMS compatível, diferencie o padrão da biblioteca do valor salvo no bloco. Aplique mudanças autorizadas em cópias ou rascunhos, confira revisões concorrentes e guarde dados para reversão. Não sobrescreva em massa um ativo compartilhado nem publique sem autorização.
6. Reprocesse as páginas e compare por ID e idioma. Teste com leitor de tela os controles críticos e amostras por classe, modelo e idioma. Confira silêncio de elementos decorativos, ausência de duplicação e acesso às descrições longas. Repita a execução para detectar alterações indevidas e registre verificações pendentes.

## Entrega

Entregue alterações solicitadas, inventário por ocorrência, instruções de reversão e totais de itens corrigidos, preservados, pendentes e não verificados. Em auditoria ou revisão, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura.
Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Verifique ambos os arquivos e registre falhas de geração.

### Exemplo

Uma lupa sozinha em um botão pode fornecer o nome “Buscar”. Se o mesmo botão já contiver o texto visível “Buscar”, deixe o `alt` da imagem vazio e confira se o leitor anuncia a ação uma única vez.

## Skills relacionadas

- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
