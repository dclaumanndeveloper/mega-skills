---
name: content-freshness-and-decay-audit
description: "Use when auditing content freshness and organic traffic decay across published archives, verifying stale claims, consolidating duplicate pages and scheduling editorial reviews. Use para auditar acervos publicados, identificar conteúdo desatualizado, links quebrados, contradições e queda de tráfego orgânico e planejar atualizações em lote."
---

# Auditoria de atualidade e desempenho de acervos publicados

Para transferir um acervo editorial entre CMS e validar o resultado, use [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md).

## Parte 1 — Análise e planejamento

1. Defina canais, idiomas, período, responsáveis e critérios de validade. Concilie exportações autorizadas do CMS, mapas do site e repositórios por ID estável. Registre URL canônica, título, público, intenção, publicação, última revisão substantiva, versão e cobertura. Preserve variantes regionais e históricas.
2. Identifique afirmações com prazo, estatísticas, preços, normas, versões e instruções. Compare com fontes primárias aplicáveis à região e à data de referência. Registre trecho, fonte, data de consulta, vigência e incerteza. Diferencie fatos históricos de orientações ainda apresentadas como atuais.
3. Verifique links e âncoras dentro do escopo autorizado, com limites de requisições. Confira destino final e relevância mesmo com resposta 200. Separe remoções confirmadas de bloqueios, autenticação, limites e falhas temporárias.
4. Agrupe páginas por tema e intenção. Compare afirmações conflitantes após conferir período, unidade, versão e público. Use similaridade para selecionar candidatos e confirme equivalência antes de recomendar consolidação.
5. Compare cliques e impressões orgânicas em períodos completos equivalentes por página e consulta. Verifique sazonalidade, demanda, indexação e mudanças de medição. Informe variação absoluta e percentual apenas com base válida. Marque dados ausentes e não atribua a queda à idade sem evidência.
6. Classifique cada item em manter, verificar, atualizar, consolidar ou propor arquivamento. Priorize risco ao leitor, alcance e urgência. Registre justificativa, responsável e prazo. Encaminhe conteúdo crítico incerto para revisão especializada mesmo com pouco tráfego.

Em **modo somente leitura**, preserve páginas, agendamentos e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Salve a versão anterior e prepare alterações por ID em cópias ou rascunhos privados. Use IA autorizada para propor correções apoiadas pelas fontes. Confira números, unidades, datas e links. Preserve autoria e data original. Registre mudanças relevantes em nota editorial.
2. Ao consolidar, escolha a página de destino pela intenção atendida. Preserve informações exclusivas, créditos e referências. Mapeie URLs e âncoras antigas para destinos equivalentes. Prepare ajustes de links e redirecionamentos sem apagar originais ou alterar rotas sem autorização.
3. No WordPress ou CMS compatível, confirme permissões e suporte a revisões. Compare a versão atual com a inventariada antes de gravar. Interrompa itens com edição concorrente. Teste um lote pequeno, preserve blocos e metadados e impeça rascunhos duplicados em reexecuções.
4. Confira diferenças, fontes, renderização e navegação em prévia. Teste a restauração em ambiente isolado. Publique somente com autorização. Após publicação, verifique destinos e compare o desempenho em nova janela equivalente, registrando fatores externos.
5. Defina revisões por risco, vencimento e mudança da fonte. Configure tarefas recorrentes autorizadas com responsável, fuso, aviso e chave por item e ciclo. Verifique a próxima execução e a ausência de duplicatas. Sem acesso ao agendador, entregue calendário proposto e marque a ativação pendente.

## Entrega

Entregue inventário priorizado, evidências por item, alterações e reversão por lote, calendário e estado de execução. Em revisão ou auditoria, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, inclusive em modo somente leitura.
Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Confira os dois arquivos e informe falhas.

### Exemplo

Se um guia de matrícula perder visitas após o encerramento das inscrições, compare o mesmo período do ano anterior. Verifique o edital vigente antes de alterar prazos.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
