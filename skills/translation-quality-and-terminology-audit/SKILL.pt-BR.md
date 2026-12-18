---
name: translation-quality-and-terminology-audit
description: "Use when auditing translation quality across multilingual documents with MQM, correcting terminology or maintaining XLIFF translations, TMX memories and TBX glossaries. Use para auditar e corrigir traduções, comparar original e tradução, verificar consistência terminológica e manter glossários e memórias de tradução."
---

# Auditoria de qualidade de traduções e consistência terminológica

## Parte 1 — Análise e planejamento

1. Preserve os originais. Identifique revisões correspondentes, domínio, público e adaptações autorizadas. Detecte idiomas por metadados e amostras de texto, confira variantes regionais e registre divergências. Marque trechos curtos ou multilíngues incertos para confirmação.
2. Leia cada formato com analisador compatível. Alinhe segmentos por ID, chave, contexto e versão. Registre divisões e fusões. Separe omissões, acréscimos e conflitos de versão. Sem fonte confiável, limite a análise à fluência e consistência interna.
3. Reúna glossários, guias de estilo e memórias aprovadas. Defina precedência por domínio e idioma. Compare o mesmo conceito entre arquivos considerando flexões, homônimos, contexto e variantes regionais permitidas.
4. Defina um perfil MQM (Multidimensional Quality Metrics) com categorias, severidades, pesos, unidade de contagem e tratamento de repetições. Registre cobertura por idioma. Se houver pontuação, informe a fórmula e o denominador. Compare apenas avaliações com critérios e amostras equivalentes.
5. Registre por ID o arquivo, segmento, par de idiomas, categoria, impacto, evidência mínima e proposta. Diferencie suspeitas automáticas de erros confirmados. Priorize inversões de sentido, negações, obrigações, riscos e valores incorretos.

Em **modo somente leitura**, grave apenas relatórios. Preserve traduções, glossários e memórias. Use `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Compare sentido e registro no contexto dos segmentos vizinhos. Interprete números, datas, moedas e unidades conforme a localidade. Confira valor, escala, fuso e precisão antes de sinalizar diferenças. Não converta moedas nem resolva ambiguidades sem referência aprovada.
2. Proponha correções com IA autorizada em cópias versionadas. Evite enviar texto confidencial a serviços externos sem permissão. Submeta ambiguidades e trechos críticos a revisores bilíngues com conhecimento do domínio. Mantenha sugestões não aprovadas separadas.
3. Em XLIFF, preserve IDs, código embutido e segmentos bloqueados. No PO, mantenha contexto, texto de origem e formas plurais do destino. Em JSON e YAML, preserve chaves, tipos, escapes e estrutura. Confira nomes, tipos e multiplicidade de variáveis e valide todas as ramificações ICU aplicáveis ao idioma.
4. Crie ou atualize o glossário TBX por conceito com definição, domínio, idioma, fonte e termos preferidos ou desaconselhados. Exporte para TMX somente pares aprovados com contexto e procedência. Preserve traduções distintas quando o sentido variar. Não sobrescreva conflitos silenciosamente.
5. Reimporte as saídas nas ferramentas de destino, valide esquema e sintaxe e compare com os originais. Teste substituição de variáveis, plurais e renderização de marcações. Investigue alterações fora do escopo e ofereça reversão por lote.
6. Repita a auditoria no mesmo conjunto. Informe contagens por categoria, severidade e idioma, separando achados corrigidos, novos e pendentes. Registre limitações de amostragem e revisões humanas ausentes.

## Entrega

Entregue alterações solicitadas, glossário, memória e histórico conforme o escopo. Em revisão ou auditoria, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura.
Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências por segmento, ações e limites. Confira os dois arquivos e informe falhas.

### Exemplo

Se “must not exceed 1,500 mg” virar “deve exceder 1.500 mg” em português brasileiro, registre a negação perdida. A troca do separador de milhar preserva o valor.

## Skills relacionadas

- [internationalization-and-localization](../internationalization-and-localization/SKILL.md)
- [course-content-localization](../course-content-localization/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
