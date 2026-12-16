---
name: audiovisual-project-archiving-and-preservation
description: "Use when archiving editable audiovisual projects, consolidating linked footage and dependencies or verifying offline reopening on another workstation. Use para preservar projetos audiovisuais editáveis, consolidar mídias vinculadas e dependências e testar a reabertura em outra estação sem acesso às fontes originais."
---

# Arquivamento e preservação de projetos audiovisuais

## Parte 1 — Análise e planejamento

1. Identifique o projeto nativo, as versões aprovadas, as sequências ou cenas a preservar e o máster de referência. Confirme se o escopo inclui todas as tomadas ou apenas as usadas, com margens para remontagem. Registre sistema, aplicativos, versões e requisitos de compatibilidade.
2. Percorra sequências aninhadas, composições, bibliotecas vinculadas e referências externas. Inventarie vídeos, áudios, legendas, imagens, texturas, simulações, fontes, plugins e LUTs em `ID | origem | uso | versão | licença | destino | estado`. Diferencie originais, proxies e caches regeneráveis.
3. Localize arquivos ausentes, colisões de nomes e lacunas na numeração de sequências. Teste leitura e decodificação e compare hashes anteriores quando disponíveis. Um novo hash registra o estado atual, inclusive de arquivos já corrompidos.
4. Estime espaço para mídias únicas, projeto, intercâmbios, cópias e restauração temporária. Compare custos locais e em nuvem, incluindo retenção, recuperação e tráfego de saída. Defina responsáveis, periodicidade de verificação e critérios de migração.

Em **modo somente leitura**, grave apenas relatórios fora do projeto. Não colete, reconecte ou converta arquivos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Consolidação e validação

1. Trabalhe sobre cópia versionada. Automatize a coleta com os recursos nativos disponíveis, como Project Manager do Premiere Pro, Collect Files do After Effects, Export Project Archive do DaVinci Resolve ou Pack Resources do Blender. Confira separadamente referências externas que a ferramenta não incorporou.
2. Preserve a estrutura de cartões e sequências. Reconecte a cópia por caminhos relativos quando possível. Confirme identidade por hash ou por ID, código de tempo e duração antes de resolver nomes repetidos. Registre o mapa de caminhos e não altere os originais.
3. Inclua dependências redistribuíveis e instruções para reinstalar itens restritos sem expor chaves. Preserve o projeto nativo, o máster e, quando compatível, XML, AAF ou EDL. Reimporte os intercâmbios e registre perdas em efeitos, automações, velocidade e cor.
4. Finalize o pacote e gere um manifesto com caminho relativo, tamanho e SHA-256 de cada arquivo, excluindo o próprio manifesto. Guarde uma cópia confiável do manifesto separadamente. Copie para destinos locais ou em nuvem autorizados, restrinja acesso e confira os hashes após a transferência.
5. Restaure em pasta vazia de outra estação ou ambiente isolado sem acesso aos volumes originais, proxies externos ou caches anteriores. Confira o manifesto antes de abrir uma duplicata restaurada. Teste também a migração em cópia se a versão do aplicativo mudar.
6. Edite e desfaça uma alteração de teste. Renderize trechos com títulos, efeitos, transições e mixagem e compare com o máster quanto a duração, sincronismo, cor e fontes. Se houver divergências, identifique a dependência, corrija em nova versão e repita a validação.
7. Registre separadamente integridade, reabertura e fidelidade visual e sonora. Sem aplicativo ou licença, marque o teste pendente. Programe novas verificações conforme a política acordada e antes de desativar ferramentas ou suportes.

## Entrega

Entregue pacote, manifesto, mapa de dependências e guia de restauração. Gere o relatório técnico em `.md` e `.pdf` fora do pacote, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, custos, evidências, severidade, ações e limites. Confira os dois arquivos e informe falhas de geração.

### Exemplo

Dois cartões contêm C001.mov. Preserve as pastas separadas, confira o hash de cada tomada e teste a reconexão com os cartões desconectados. Compare os dois cortes com o máster.

## Skills relacionadas

- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [backup-and-recovery](../backup-and-recovery/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
