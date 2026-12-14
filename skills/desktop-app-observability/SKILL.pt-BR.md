---
name: desktop-app-observability
description: "Use when diagnosing slow launches, unresponsive windows, or native crashes in packaged Windows, macOS, and Linux desktop apps, including missing symbols and reports delayed by offline use. Use para diagnosticar abertura lenta, janelas sem resposta e falhas nativas em apps desktop empacotados para Windows, macOS e Linux."
---

# Observabilidade de aplicativos desktop

## Parte 1 — Leitura e avaliação

1. Identifique builds instalados, canais de atualização, sistemas operacionais, arquiteturas, runtime nativo, coletor existente e responsável por incidentes. Inventarie os relatórios de falha e travamento disponíveis no sistema, a identidade dos artefatos e os símbolos de depuração.
2. Defina os marcos da abertura, do início do processo à primeira janela pronta para interação, usando um relógio monotônico. Separe inicializações a frio e a quente e acompanhe separadamente as tentativas que não chegam ao ponto de prontidão. Defina como detectar travamentos pelo loop de eventos da interface e considere suspensão e retomada.
3. Revise a configuração de coleta, campos sensíveis, requisitos de consentimento, comportamento offline e retenção. Em pedidos de revisão, entregue `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e registre as lacunas em modo somente leitura.

## Parte 2 — Implementação e verificação

1. Reutilize um coletor aprovado. Meça separadamente latência de abertura, tentativas sem sinal de prontidão, travamentos e encerramentos inesperados. Agrupe por build, família e versão do sistema e arquitetura, com valores limitados. Compare grupos equivalentes entre releases e mostre denominadores, cobertura da amostra e atrasos de entrega. Diferencie ausência de relatórios de zero falhas.
2. Arquive no CI os símbolos do build empacotado. Associe cada módulo e arquitetura por GUID e idade do PDB no Windows, UUID do Mach-O nos dSYMs do macOS e build ID do ELF no Linux. Marque divergências como não resolvidas e meça a proporção de relatórios com pilhas úteis. Use [Monitoramento e triagem de erros no Sentry](../sentry-error-monitoring-and-triage/SKILL.md) para configurar o Sentry quando aplicável.
3. Prefira diagnósticos pequenos e sanitizados. Remova segredos, caminhos pessoais e conteúdo do usuário antes de armazenar ou enviar. Restrinja despejos de memória a diagnósticos autorizados, com controle de acesso e prazo de retenção. Limite a fila offline por tamanho e idade, confira a autorização novamente antes do envio e elimine duplicatas pelo identificador do evento.
4. Em um canal de teste, valide o build empacotado com um encerramento controlado, um travamento recuperável da interface e um atraso de abertura induzido. Confira a correspondência dos símbolos, o alerta de abertura lenta com taxa de encerramentos estável e a entrega offline sem duplicação. Registre as combinações de sistema e arquitetura testadas.
5. Defina volumes mínimos de amostra e limites para comparar releases. Encaminhe regressões confirmadas ao responsável pela versão e use [Distribuição de aplicativos desktop nativos](../desktop-release-and-distribution/SKILL.md) para promoção e recuperação. Entregue painéis, critérios de alerta, evidências, cobertura de símbolos pendente e limites de coleta.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma versão empacotada em Qt abre mais devagar no Windows ARM64, enquanto a taxa de encerramentos inesperados permanece estável. Compare os percentis de abertura a frio com os da versão anterior no mesmo sistema e arquitetura, considerando também as tentativas sem sinal de prontidão. Confirme que o alerta de teste dispara e que um relatório capturado offline aponta para o build correto após o envio.

Em uma instalação parcial, aplique verificações mínimas equivalentes e registre as pendências.
