---
name: smart-contract-development-and-security
description: "Use when writing, reviewing, or testing smart contracts (for example Solidity on EVM chains), including access control, reentrancy, upgradeability, testing, and safe deployment. Use para escrever, revisar e testar smart contracts (por exemplo, Solidity em redes EVM): controle de acesso, reentrância, upgrade, testes e implantação segura."
---

# Smart contracts: desenvolvimento e segurança

Esta skill trata do **código que roda on-chain**, onde o erro costuma ser irreversível. A revisão de segurança de código tradicional fica em `../cybersecurity-review/SKILL.md`, chaves e carteiras em `../cryptographic-key-lifecycle/SKILL.md`, segredos de implantação em `../secrets-and-credential-management/SKILL.md`, fuzzing e análise estática em CI em `../security-testing-automation/SKILL.md` e valores monetários off-chain em `../monetary-data-and-currency-conversion/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Identifique a rede, a linguagem e o compilador (versão fixada), as bibliotecas usadas e o que o contrato guarda e controla: fundos, permissões, estado de governança ou dados. Registre quem pode chamar cada função e se o contrato é atualizável.
2. Revise as classes de falha mais comuns: reentrância (efeitos antes das interações, mutex, padrão checks-effects-interactions), controle de acesso ausente ou excessivo, aritmética e conversão de tipos, dependência de `tx.origin`, `block.timestamp` ou de oráculos manipuláveis, ordem de transações e front-running, `delegatecall` e `selfdestruct`, chamadas externas sem tratamento de falha e negação de serviço por laços ilimitados.
3. Revise o desenho: menor superfície de privilégio (papéis separados, multisig e atraso para operações críticas), pausa de emergência com limites claros, upgrade por proxy com cuidado com o layout de armazenamento e a inicialização, e dependências auditadas em vez de código copiado.
4. Verifique o ciclo de implantação: parâmetros revisados, verificação do código-fonte no explorador, rede de teste antes da principal e plano de resposta se uma falha for descoberta.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem implantar nem assinar transações.

## Parte 2 — Implementação e validação

1. Prefira bibliotecas auditadas e mantidas, versão do compilador fixada e funções mínimas. Aplique checks-effects-interactions, controle de acesso explícito e validação de entradas, e emita eventos para toda mudança relevante de estado.
2. Teste com um framework da stack (por exemplo, Foundry ou Hardhat): casos de sucesso e falha, permissões, limites numéricos, testes de propriedade e fuzzing para invariantes (por exemplo, a soma dos saldos nunca excede o total) e simulação em um fork da rede para integrações.
3. Rode análise estática e revise manualmente cada achado; analisadores geram falsos positivos e não substituem a revisão. Para contratos que guardam valor, planeje auditoria independente antes da rede principal.
4. Implante primeiro em rede de teste com chaves dedicadas e sem segredos no repositório, valide o comportamento, verifique o código e só então publique, com limites iniciais de valor.
5. Registre as decisões, os riscos aceitos e o procedimento de pausa, upgrade e comunicação em caso de incidente.

## Entrega

Entregue os achados, as correções, os testes (inclusive de invariantes), a configuração de implantação sem segredos e o que não foi verificado. Nunca assine transações na rede principal nem manipule fundos reais sem autorização explícita.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um contrato de saque, atualize o saldo antes da chamada externa, adicione proteção contra reentrância e teste as invariantes de saldo e de transferência com dados sintéticos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
