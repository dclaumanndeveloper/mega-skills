---
name: research-data-publishing-and-fair
description: "Use when preparing research datasets for FAIR publication, validating DataCite metadata, reproducibility and repository deposits. Use para publicar dados científicos segundo os princípios FAIR, preparar metadados DataCite e validar pacotes de depósito e DOI."
---

# Publicação de dados científicos e princípios FAIR

Para pré-registrar hipóteses e verificar desvios do protocolo de pesquisa, use [research-preregistration-and-study-protocols](../research-preregistration-and-study-protocols/SKILL.md).

## Parte 1 — Análise e planejamento

1. Inventarie dados brutos, derivados, código, documentação e resultados associados. Registre origem, versão, responsáveis, formatos, volume, transformações, direitos de terceiros e exigências do financiador e da instituição.
2. Avalie cada dimensão FAIR com evidência, lacuna e ação. Confira identificador e indexação para localização, protocolo e condições de acesso, formatos e vocabulários para interoperabilidade, licença e proveniência para reutilização. Dados restritos podem seguir FAIR.
3. Verifique finalidade, base legal, consentimento quando aplicável, aprovação ética e transferências sob a LGPD e regras pertinentes. Examine identificadores diretos, combinações raras, texto livre e metadados. Pseudonimização não garante anonimato. Encaminhe riscos sem solução ao responsável e bloqueie a divulgação afetada.
4. Compare Zenodo, Figshare, a instalação Dataverse considerada e repositórios da área. Consulte políticas vigentes sobre DOI, versões, limites, embargo, acesso controlado e preservação. Justifique o destino, a licença por componente e o nível de acesso por arquivo.

Em **modo somente leitura**, analise os materiais disponíveis e grave apenas relatórios sem dados pessoais desnecessários. Não crie depósitos nem reserve identificadores. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Preserve originais e monte uma versão local com lista explícita de arquivos permitidos. Separe materiais públicos e restritos. Exclua chaves de associação, credenciais e arquivos temporários. Minimize ou agregue dados conforme autorizado e reavalie risco de reidentificação e perda de utilidade.
2. Gere README, histórico de versões, instruções de citação e dicionário com variável, definição, tipo, unidade, domínio e códigos de ausência. Documente dependências, semente quando aplicável, ordem de execução e procedimento para solicitar acesso.
3. Mapeie os campos do repositório ao esquema DataCite aceito. Confira criadores, título, entidade publicadora, ano, tipo Dataset, versão, direitos e relações com artigo e versões anteriores. Confira se o DOI está reservado ou registrado e se identifica uma versão específica ou o conjunto inteiro. Nunca invente identificadores. Marque campos pendentes do provedor.
4. Gere manifesto SHA-256 com caminho relativo, tamanho e hash de cada arquivo de entrega, excluindo o próprio manifesto. Confira a lista completa após copiar ou extrair o pacote. Teste em cópias a detecção de arquivo ausente, extra e alterado.
5. Em ambiente limpo e autorizado, confira formatos e dicionário, execute o código revisado e compare tabelas e figuras com os resultados de referência usando tolerâncias justificadas. Registre divergências e etapas não executadas. Se faltarem dados restritos, delimite o que foi possível reproduzir.
6. Antes de qualquer envio externo ou reserva, confirme autorização para o destino e a versão. Inspecione a prévia pública, inclusive nomes, descrições e anexos. Teste se acessos anônimos respeitam restrições. Exija autorização explícita para publicar, separada da criação do rascunho.
7. Após publicação autorizada, confira recibo, resolução do DOI, versão, licença, visibilidade e integridade dos arquivos acessíveis. Consulte o estado remoto antes de repetir uma operação incerta. Documente falhas e correções sem sobrescrever versões citadas.

## Entrega

Entregue matriz FAIR, pacote, metadados, manifesto, instruções de reprodução e estado do depósito conforme o escopo. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Se a instituição permitir divulgar apenas estatísticas agregadas, prepare a tabela aprovada e um catálogo sem identificadores pessoais. Descreva como solicitar os microdados e indique quais resultados dependem desse acesso.

## Skills relacionadas

- [research-grant-proposal-and-funding](../research-grant-proposal-and-funding/SKILL.md)
- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md)
- [data-quality-validation](../data-quality-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
