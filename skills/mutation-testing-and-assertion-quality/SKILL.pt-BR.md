---
name: mutation-testing-and-assertion-quality
description: "Use when diagnosing weak assertions, running mutation tests, or integrating mutation testing into CI. Use ao medir a qualidade das asserções, melhorar testes ou configurar análise de mutação no CI."
---

# Testes de mutação e qualidade das asserções

## Parte 1 — Leitura e planejamento

1. Leia a suíte, a configuração do runner e o CI. Identifique regras de negócio críticas e selecione um escopo inicial com fontes e testes relacionados. Escolha uma ferramenta compatível com a stack, como Stryker, PIT ou mutmut.
2. Confirme que a suíte original passa antes de medir mutações. Rode a ferramenta em um ambiente descartável quando ela alterar arquivos, preservando mudanças em andamento. Registre commit, ferramenta, versão, escopo, duração e configuração.
3. Separe mutantes detectados, sobreviventes, não cobertos, inválidos e execuções com timeout. Inspecione sobreviventes para distinguir lacunas de teste e possíveis mutações equivalentes. Registre o comportamento afetado e a evidência de cada achado relevante.
4. Entregue um relatório com a referência inicial, a definição da métrica da ferramenta, as limitações e as melhorias priorizadas. Em pedidos de diagnóstico, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reforce testes a partir dos comportamentos esperados. Cubra valores de fronteira, caminhos de erro e efeitos observáveis. Reutilize a infraestrutura de testes e evite acoplar as asserções a detalhes internos sem relevância para o contrato.
2. Execute a suíte original e repita a análise com o mesmo escopo, parâmetros e versão da ferramenta. Compare a detecção das mutações e a duração. Documente exclusões justificadas e investigue timeouts e resultados intermitentes separadamente.
3. Configure o CI conforme o orçamento disponível. Use análise incremental em pull requests quando a ferramenta identificar os testes e módulos afetados. Quando essa seleção for insuficiente, amplie o escopo e use uma execução periódica mais abrangente quando couber.
4. Publique o relatório como artefato do CI. Se houver um limite obrigatório aprovado para a métrica, baseie-o na referência inicial e defina como tratar falhas de infraestrutura, relatórios incompletos e mudanças no escopo.
5. Entregue os testes ajustados, a configuração do CI, a comparação antes e depois e os comandos de reprodução. Identifique módulos e condições que ficaram fora da validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma função tem cobertura alta mas poucos testes falham ao alterá-la, rode a análise de mutação, identifique os mutantes sobreviventes, reforce as asserções e integre a verificação ao CI.

## Skills relacionadas

- [automated-regression-testing](../automated-regression-testing/SKILL.md) para estruturar a suíte de regressão.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) para investigar resultados intermitentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
