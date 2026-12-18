---
name: web-content-archiving-and-preservation
description: "Use when archiving authorized web publications as WARC and WACZ, validating historical snapshots and testing offline replay. Use para arquivar páginas web autorizadas em WARC e WACZ, preservar versões históricas e validar a reprodução offline."
---

# Arquivamento e preservação de conteúdo digital

Para digitalizar e catalogar acervos culturais com visualização IIIF, use [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme URLs iniciais, domínios, caminhos, direitos, destino e responsável. Liste páginas, artigos, documentos, imagens e dependências externas a partir de inventários autorizados.
2. Priorize publicações prestes a sair do ar, recursos externos frágeis e conteúdo dinâmico. Defina quais textos, mídias, links e interações precisam funcionar offline por tipo de página.
3. Planeje capturas antes de mudanças e em intervalos proporcionais à frequência de atualização. Defina limites de taxa, profundidade, duração, volume, acesso e retenção.
4. Separe recursos permitidos, excluídos e pendentes de autorização. Não contorne controles de acesso. Evite registrar cookies, credenciais, parâmetros sensíveis ou dados pessoais desnecessários.

Em **modo somente leitura**, examine inventários e arquivos existentes. Grave apenas relatórios, sem capturar, reagendar ou reparar. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Configure uma tarefa repetível com Browsertrix Crawler ou equivalente, perfil limpo e limites aprovados. Restrinja requisições e redirecionamentos ao escopo. Para conteúdo dinâmico, aguarde elementos críticos e carregue recursos sob demanda sem enviar formulários.
2. Grave respostas em WARC e gere WACZ com índices, lista de páginas e metadados. Inspecione cabeçalhos e conteúdo antes de liberar o pacote. Isole capturas sensíveis e restrinja o acesso.
3. Crie uma versão por execução, sem sobrescrever anteriores. Registre ID, UTC, URLs, status HTTP, ferramenta, configuração sanitizada, exclusões e falhas. Guarde o manifesto SHA-256 dos arquivos em local protegido separado e confira após cada cópia.
4. Valide registros WARC, índices e recursos declarados no WACZ com ferramentas compatíveis. Compare URLs previstas e capturadas. Liste ausências, respostas de erro e arquivos truncados mesmo quando os hashes conferirem.
5. Abra o WACZ em um reprodutor local isolado, com cache vazio e acesso externo bloqueado. Verifique páginas críticas e amostras por modelo contra os critérios definidos. Registre dependências ausentes, diferenças visuais e funções indisponíveis.
6. Compare versões por URL, texto e hashes dos recursos. Distinga mudanças editoriais de falhas de captura. Teste a detecção de corrupção em cópia descartável. Restaure de réplica verificada ou faça nova captura com outra data, preservando o histórico.

## Entrega

Entregue inventário, política de captura, arquivos autorizados, manifesto, diferenças e instruções de reprodução. Indique o que foi testado e o que ficou pendente. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Antes da migração de um portal, preserve a reportagem e seus anexos. Se o gráfico essencial desaparecer offline, marque a captura como incompleta mesmo com SHA-256 válido.

## Skills relacionadas

- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)
- [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
