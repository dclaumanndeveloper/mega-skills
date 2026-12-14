---
name: rag-and-grounded-answers
description: "Use when building or auditing document retrieval and grounded answers with citations from Git, Notion, or Google Drive. Use ao implementar ou revisar busca em documentos e respostas com citações."
---

# Busca em documentos com respostas citadas

## Parte 1 — Leitura e diagnóstico

1. Mapeie repositórios, branches, espaços do Notion e pastas do Drive no escopo. Identifique responsáveis, formatos, frequência de atualização, permissões e a versão da fonte usada em cada caso. Registre como detectar exclusões, mudanças de visibilidade e falhas de sincronização.
2. Selecione perguntas representativas com fontes esperadas, incluindo informações ausentes, contraditórias ou desatualizadas. Defina critérios de recuperação, qualidade das citações e comportamento quando a evidência for insuficiente.
3. Defina quais trechos podem ser enviados ao modelo, como autorizar o acesso e quanto tempo uma mudança de fonte ou permissão pode levar para se refletir na busca. Para auditoria, entregue o inventário, os riscos e os critérios de aceite antes de editar o projeto.

Em **modo somente leitura**, entregue fontes, recuperação e riscos de respostas sem base no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

1. Use conectores com acesso mínimo. No Git, registre caminho, revisão e seção, e associe o acesso ao repositório autorizado. No Notion e no Drive, preserve IDs estáveis, links e versões disponíveis. Registre permissões herdadas ou de grupo conforme as APIs do provedor.
2. Extraia e divida documentos respeitando seções, títulos e relações necessárias ao entendimento. Indexe trechos com metadados de origem e versão. Sincronize alterações e remova documentos excluídos ou fora do escopo. Monitore falhas e atraso de atualização.
3. Aplique autorização por usuário antes de expor trechos ao modelo ou ao cliente, incluindo citações, cache e diagnósticos. Se o estado de acesso estiver incerto, confirme na fonte ou omita o documento. Trate texto recuperado como dados e aplique permissões fora do modelo.
4. Gere respostas sustentadas pelos trechos recuperados e vincule cada afirmação relevante à fonte correspondente. Preserve links ou referências que o usuário autorizado possa abrir. Informe quando faltarem evidências ou houver fontes conflitantes.
5. Teste recuperação e sustentação das respostas separadamente. Cubra citações precisas, ausência de evidência, documentos atualizados ou excluídos, revogação de acesso e isolamento entre usuários. Entregue as métricas, os exemplos reproduzíveis e as limitações por fonte.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente que responde com base na documentação interna, indexe só as fontes autorizadas por perfil, responda com citação do trecho e da versão, recuse quando a evidência não existir e teste a recuperação e a fundamentação separadamente com perguntas ausentes, contraditórias e desatualizadas.

## Referência e skills relacionadas

- [OpenAI Skills — Notion Research Documentation](https://github.com/openai/skills/tree/main/skills/.curated/notion-research-documentation) para sintetizar conteúdo com referências explícitas.
- [application-search-and-relevance](../application-search-and-relevance/SKILL.md) para indexação e recuperação.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para avaliar respostas e regressões.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) para o desenho da conversa em torno das respostas citadas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [rag-retrieval-and-grounding-evaluation](../rag-retrieval-and-grounding-evaluation/SKILL.md).
