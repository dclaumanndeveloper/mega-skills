---
name: safe-test-data
description: Use when generating synthetic test data or masking authorized datasets for development, CI, load testing, migrations, or staging. Use também para gerar dados sintéticos ou mascarar cópias autorizadas para testes e homologação.
---

# Dados seguros para testes e homologação

Prepare dados que cubram o comportamento esperado e os casos de borda. Preserve contratos, relações e características relevantes da carga.

## 1. Definir requisitos

- Identifique ambiente de destino, motores e formatos, versão do esquema, volume, cenários, consumidores e critérios de aceitação. Reutilize geradores, fixtures, seeds e pipelines do projeto.
- Identifique chaves, referências, restrições, distribuições necessárias e regras de negócio. Inclua casos como nulos permitidos, limites de precisão, datas e estados de erro. Use [data-quality-validation](../data-quality-validation/SKILL.md) para verificar regras e [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para localizar campos replicados e dependências.

## 2. Gerar do zero

- Gere fixtures pequenas para regressão e conjuntos configuráveis para carga ou migração. Fixe sementes e datas de referência quando a reprodutibilidade importar. Registre versão do gerador, parâmetros e comando de execução.
- Crie relações na ordem correta. Preserve valores de fronteira e consistência entre itens, totais e estados. Use endereços de teste, identificadores fictícios e sandboxes de pagamentos. Isole e-mail, SMS, webhooks e outras integrações externas.

## 3. Mascarar uma cópia autorizada

- Confirme autorização para origem, recorte, tratamento e destino. Extraia o mínimo necessário por acesso de leitura. Processe o material bruto em área isolada e restrita antes de copiar para homologação, CI ou qualquer ambiente de consumo.
- Inventarie identificadores diretos e indiretos, texto livre, JSON, anexos, logs e segredos. Prefira excluir campos desnecessários e substituir valores sensíveis. Use mapeamento consistente entre tabelas quando necessário. Teste colisões, unicidade e integridade referencial. Proteja chaves e tabelas de mapeamento separadamente.
- Avalie reidentificação por combinações raras e cruzamentos com outras fontes. Trate dados pseudonimizados como sensíveis. Mantenha a saída bloqueada quando ainda houver identificadores originais, segredos ou cobertura insuficiente. Aplique a política de retenção para cópias intermediárias e resultados.

## 4. Verificar e entregar

- Teste schema, relações, regras de negócio, cobertura dos cenários e tamanho. Faça verificações automatizadas de dados sensíveis residuais e revise superfícies não estruturadas no ambiente protegido. Para carga, compare distribuições relevantes e documente simplificações.
- Carregue o conjunto em destino de teste autorizado e execute os fluxos pertinentes, incluindo reexecução do seed ou importação quando suportada. Confirme que o ambiente usa credenciais e destinos de teste.
- Entregue gerador ou pipeline, fixtures ou referência de acesso, instruções reproduzíveis e relatório sanitizado com testes, limitações e pendências. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para testar arredondamento em pedidos, gere clientes fictícios, itens e pagamentos sandbox e fixe casos com descontos e valores no limite. Se o cenário exigir uma cópia autorizada, substitua identidades com o mesmo mapeamento entre tabelas e valide os totais e as referências antes de liberar o conjunto.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
