---
name: integration-test-dependencies
description: "Use when isolating integration test dependencies with disposable services, API simulations or consumer-driven contract tests with test doubles. Use ao configurar bancos e filas descartáveis, simular APIs externas ou verificar contratos entre consumidor e provedor com dublês de teste em testes de integração."
---

# Dependências isoladas para testes de integração

## Parte 1 — Leitura e planejamento

1. Leia o runner, o pipeline de CI e as integrações exercitadas pela suíte. Para cada dependência, registre a versão, o contrato, os cenários cobertos e o estado que precisa ser isolado.
2. Use serviços reais descartáveis quando o teste depender de comportamento do banco, da fila ou de outro serviço disponível em imagem. Defina quais APIs externas serão simuladas e como verificar a aderência da simulação ao contrato do provedor.
3. Planeje o ciclo de vida dos recursos, a prontidão, os dados de teste, o paralelismo, o tempo máximo e a coleta de diagnóstico. Identifique diferenças de suporte entre o ambiente local e o CI.
4. Entregue a matriz de dependências, as lacunas de cobertura e o plano de validação. Para pedidos de auditoria, encerre nesta etapa.

## Parte 2 — Implementação e testes

1. Use Testcontainers, Docker Compose ou o mecanismo já adotado no projeto para provisionar serviços descartáveis. Fixe versões de imagens, atribua portas sem colisão e passe os endereços atribuídos à aplicação antes de iniciar os testes.
2. Aguarde prontidão com verificações compatíveis com o serviço e limite o tempo de espera. Aplique as migrações relevantes, carregue dados mínimos determinísticos e isole banco, esquema, fila ou namespace conforme a unidade de paralelismo.
3. Simule APIs externas na fronteira HTTP com respostas versionadas e dados fictícios. Verifique método, rota, parâmetros e formato do corpo quando relevantes. Cubra sucesso, erros de negócio, timeout, indisponibilidade e retentativas previstas no contrato.
4. Faça requisições inesperadas falharem de forma visível no teste e mantenha os destinos de produção fora da configuração. Compare a simulação com a especificação ou com verificações autorizadas no sandbox do provedor quando disponíveis.
5. Garanta a limpeza dos recursos inclusive em falhas parciais de inicialização. Preserve diagnósticos úteis antes da limpeza. Valide a suíte a partir de um ambiente limpo, em série, em paralelo e no CI quando disponível.
6. Para serviços que se integram entre si, adote testes de contrato orientados ao consumidor (por exemplo, Pact): o consumidor publica as interações de que depende, o provedor as verifica na própria suíte e o pipeline impede a publicação quando o contrato quebra. Use dublês de teste (stubs, mocks, fakes) na fronteira do componente, evite simular o que o próprio teste deveria exercitar e confira que o dublê continua aderente ao contrato real.
7. Entregue as alterações, os comandos de execução, os cenários verificados e as diferenças observadas entre a simulação e o serviço real.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para testar um serviço que usa banco e fila, suba instâncias descartáveis por teste, simule a API externa com respostas gravadas e confirme que os testes não dependem de serviços compartilhados.

## Skills relacionadas

- [automated-regression-testing](../automated-regression-testing/SKILL.md) para organizar a suíte e as verificações de CI.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) para diagnosticar falhas intermitentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
