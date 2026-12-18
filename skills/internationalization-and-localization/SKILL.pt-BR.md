---
name: internationalization-and-localization
description: "Use when adding or auditing internationalization and localization in new or existing applications. Use ao planejar, implementar ou revisar suporte a idiomas e formatos regionais."
---

# Internacionalização e localização de aplicações

Para comparar traduções entre documentos e revisar terminologia com MQM, use [translation-quality-and-terminology-audit](../translation-quality-and-terminology-audit/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia a stack, as rotas, a configuração de renderização e os pontos que produzem conteúdo para usuários, incluindo frontend, respostas da API, e-mails e documentos. Em projetos existentes, inventarie textos fixos, frases concatenadas e formatos dependentes do ambiente. Em projetos novos, use os primeiros fluxos para definir as convenções de catálogo e formatação.
2. Defina os idiomas e regiões suportados com tags BCP 47. Registre a precedência de escolha entre rota, preferência explícita e idioma do navegador, além do idioma padrão e da cadeia de fallback. Defina moeda e fuso horário a partir dos dados do negócio ou das preferências do usuário.
3. Defina quem mantém as traduções, quais mensagens precisam de contexto e como o CI vai validar chaves, variáveis e plurais. Priorize jornadas críticas e planeje a migração por módulo em projetos existentes, preservando URLs e contratos consumidos por integrações.
4. Entregue o inventário, as regras de seleção e fallback e os critérios de aceite. Quando o pedido for de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize a biblioteca e as convenções da stack. Em projetos novos, configure os catálogos e a resolução de idioma antes de expandir as telas. Em projetos existentes, migre textos por jornada e preserve o comportamento no idioma padrão durante a transição.
2. Extraia frases completas com chaves estáveis, variáveis tipadas e pluralização adequada ao idioma. Use APIs de internacionalização para números, moedas e datas. Preserve códigos de erro, valores monetários, instantes e demais dados em formatos estáveis nos contratos da API.
3. Propague o idioma selecionado aos pontos que geram conteúdo. Em SSR, alinhe a seleção entre servidor e navegador e a inclua na chave de cache ou configure a variação da resposta. Atualize os atributos de idioma e direção do documento e valide layouts da direita para a esquerda quando houver idiomas desse tipo.
4. Teste seleção e troca de idioma, fallback, chaves ausentes, paridade de variáveis, regras de plural, textos longos, moeda, fuso e viradas de data. Confira páginas, mensagens de erro e notificações nos idiomas suportados. Use pseudolocalização para revelar textos fixos e problemas de layout.
5. Entregue as alterações, os resultados dos testes e a lista de traduções pendentes, com instruções para adicionar um idioma e verificar sua cobertura.

## QA linguístico antes do release

1. Selecione jornadas de maior risco por localidade, incluindo checkout, confirmações e estados de erro e recuperação. Registre o build, a localidade exata, o dispositivo, o glossário e o texto de origem. Inclua notificações e e-mails quando fizerem parte da jornada.
2. Peça a uma pessoa proficiente no idioma e familiarizada com o mercado que percorra o build localizado. Revise significado, terminologia, tom, clareza e expectativas regionais em contexto. Confira substituições e variantes, incluindo valores, plurais e rótulos curtos e longos. Encaminhe dúvidas de redação jurídica ou comercial ao responsável.
3. Registre cada problema com localidade, build, tela ou chave da mensagem, passos, significado esperado, texto atual, proposta, severidade e evidência sanitizada. Priorize textos que possam induzir o usuário a erro sobre cobranças, obrigações ou próximas ações.
4. Revalide as correções em contexto e confira as variantes afetadas. Entregue o resultado por localidade e jornada, com responsável pela revisão, pendências e localidades ainda não avaliadas. Registre a revisão humana como pendente quando não houver uma pessoa qualificada disponível.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para internacionalizar uma tela, extraia os textos para arquivos de tradução, use formatação de datas, números e moedas por localidade e teste um idioma com textos mais longos e outro com escrita da direita para a esquerda.

## Skills relacionadas

- [frontend-design](../frontend-design/SKILL.md) para ajustes de interface e responsividade.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para revisar idioma do documento e conteúdo acessível.
- [course-content-localization](../course-content-localization/SKILL.md) para localizar conteúdo de cursos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
