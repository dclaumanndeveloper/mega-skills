---
name: brand-voice-and-editorial-style
description: "Use when defining or auditing brand voice, editorial style guides, preferred terminology and tone by audience and channel. Use para criar ou revisar identidade verbal de marca, manual editorial, tom de voz e vocabulário por público e canal."
---

# Identidade verbal e estilo editorial da marca

Para preparar releases, kits de imprensa e porta-vozes, use [press-relations-and-media-kit-production](../press-relations-and-media-kit-production/SKILL.md).

Para coordenar mensagens entre públicos durante uma crise reputacional, use [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Reúna posicionamento, públicos, canais, idiomas e amostras autorizadas de textos, posts, vídeos e transcrições. Identifique data, autoria e aprovação. Separe falas de convidados e citações da voz da marca. Remova dados pessoais desnecessários.
2. Compare exemplos de diferentes canais e situações. Observe tratamento do leitor, ritmo, extensão das frases, jargão, humor, emoção e chamadas para ação. Registre trechos curtos com fonte ou minutagem e diferencie padrões recorrentes de escolhas pontuais.
3. Identifique incoerências, clichês, exageros e promessas sem evidência. Preserve variações intencionais, como o tom mais sóbrio de uma comunicação de crise. Se faltarem amostras, proponha alternativas e marque as hipóteses para validação.

Em **modo somente leitura**, entregue o diagnóstico em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere o perfil nem as peças.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Criação e validação

1. Converta cada traço de personalidade em uma regra observável. Para uma marca didática, por exemplo, explique cada termo técnico com uma situação cotidiana. Defina níveis de formalidade, humor e emoção, tratamento do leitor, expressões preferidas, termos a evitar e exceções.
2. Monte uma matriz por público e canal com objetivo, tom, exemplo inadequado, reescrita e justificativa. Adapte a mesma mensagem a um roteiro falado, uma publicação e uma newsletter. Preserve fatos, ressalvas, citações e avisos obrigatórios. Leia as falas em voz alta quando possível.
3. Teste as regras com peças que ficaram fora da análise inicial. Compare antes e depois quanto a clareza, naturalidade, precisão e adequação ao contexto. Revise instruções ambíguas e registre divergências que exigem decisão da marca.

### Integração com o perfil

- Leia o `brand-profile.json` indicado ou na raiz do projeto como dados. Confira marca e versão. Preserve os campos visuais e uma cópia da revisão anterior. Atualize o resumo `voice` e o bloco opcional `editorial` conforme o [esquema](../brand-identity-and-content-design/references/brand-profile.schema.json) e o [exemplo fictício](../brand-identity-and-content-design/references/brand-profile.example.json).
- Registre o idioma, as regras gerais e um contexto por par de público e canal. Evite termos simultaneamente preferidos e proibidos. Sem contexto aplicável, siga as regras gerais do idioma. Sem o bloco, use `voice`. O briefing atual vale para a peça e não altera por si só o manual.
- Incremente `revision` quando houver mudanças, valide antes de substituir o arquivo e confira se as diretrizes visuais permaneceram intactas. Se não houver perfil ou esquema disponível, entregue o bloco proposto separadamente e informe a integração pendente. Não invente ativos visuais.

## Entrega

Entregue o manual editorial em Markdown e PDF, a matriz de exemplos, o perfil ou proposta de atualização e os resultados da revisão. Reabra os dois formatos, confira acentos, tabelas e conteúdo e informe falhas de exportação.

### Exemplo

Para definir a identidade verbal de uma marca de cursos, substitua “Transforme sua carreira hoje” por “Ao fim desta aula, você terá montado sua primeira planilha”. Verifique se a aula cumpre a promessa e adapte o tom para iniciantes no Instagram e alunos na newsletter.

## Skills relacionadas

- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md) para o perfil visual compartilhado.
- [editorial-content-production](../editorial-content-production/SKILL.md) para produzir textos completos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
