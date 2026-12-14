---
name: learning-credential-issuance
description: "Use when a course needs certificates or verifiable learning credentials, including LMS issuance, QR verification, corrections, reissuance, or revocation. Use ao emitir ou verificar credenciais de aprendizagem."
---

# Certificados digitais e credenciais verificáveis

## Parte 1 — Leitura e planejamento

1. Identifique o emissor, o responsável por aprovar correções e a fonte oficial de matrícula, conclusão e aprovação. Defina elegibilidade por oferta e versão do curso, os requisitos de presença ou nota quando aplicáveis e como tratar dispensas, recuperação e correções posteriores.
2. Escolha emissão nativa no LMS ou integração conforme o formato e o uso. Para um PDF com verificação online, defina a página oficial que confirma o registro, o emissor, o curso, a data e o estado. Se houver requisito de portabilidade ou verificação criptográfica, confirme o padrão aceito pelo destinatário, como Open Badges 3.0, e documente como verificar a prova, o emissor e o estado da credencial. O QR deve apontar para a verificação oficial. Sua presença no PDF, por si só, não atesta a origem do arquivo.
3. Defina os campos exibidos no certificado e na consulta pública, as permissões e a retenção. Use identificador opaco e difícil de adivinhar no link. Evite CPF, e-mail, matrícula e nota na URL ou na consulta pública. Documente quais atributos o verificador precisa conferir e exiba apenas o mínimo autorizado. Se a identidade tiver de ser conferida de modo restrito, use acesso controlado ou um mecanismo de compartilhamento autorizado pelo titular.
4. Defina o ciclo de vida e o histórico de auditoria. Diferencie emissão pendente, ativa, substituída, revogada e expirada quando houver validade. Especifique se correção de nome gera substituição e quem pode autorizar nova emissão após revogação.

## Parte 2 — Implementação e validação

1. Configure o modelo, a verificação por link ou QR e o fluxo acionado pelo LMS. Confirme a elegibilidade na fonte oficial antes de emitir. Use uma chave de idempotência estável por aluno, oferta e tipo de credencial para a emissão inicial, com restrição de unicidade para evitar duplicatas em processamento concorrente. Para substituições, use um identificador próprio de operação, mantenha-o estável em novas tentativas e preserve o vínculo com o registro original.
2. Após timeout do provedor, consulte a operação pelo identificador ou pela chave de idempotência antes de reenviar. Enquanto o resultado for desconhecido, mantenha a emissão pendente de conciliação. Se o provedor não permitir confirmar a operação, encaminhe para resolução manual antes de repetir. Ao processar eventos repetidos ou fora de ordem, confira o estado atual e preserve a revogação até uma nova emissão autorizada. Registre emissão, correção e revogação com responsável, horário e referência, evitando dados pessoais desnecessários nos logs.
3. Em correção de nome, confirme a grafia com a fonte autorizada, prepare a substituição e, no registro oficial, confirme em uma única transição a ativação do novo certificado e a baixa do anterior, sem expor o nome anterior na consulta pública. Em caso de revogação, verifique se a consulta deixa de indicar validade e se caches refletem a mudança. Se o serviço de consulta estiver indisponível, exiba que o estado não pôde ser confirmado.
4. Teste com matrículas sintéticas a aprovação, a inelegibilidade, o evento duplicado ou fora de ordem, o timeout após uma emissão bem-sucedida, a correção de nome, a reemissão e a revogação. Leia o QR em um arquivo gerado e confira a resposta para links adulterados, substituídos ou revogados. Para credenciais assinadas, teste a verificação de integridade e o comportamento após rotação de chave conforme o padrão adotado.

Entregue a regra de elegibilidade, a configuração de emissão, o modelo de certificado, o fluxo de verificação e os resultados dos testes. Marque como pendentes os testes que dependam de um LMS ou provedor ainda indisponível.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao emitir certificados na conclusão do curso, gere um identificador verificável com QR, permita checar a autenticidade e defina o procedimento de correção, reemissão e revogação.
