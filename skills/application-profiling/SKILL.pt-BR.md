---
name: application-profiling
description: "Use when diagnosing server-side application CPU, memory, allocation, lock, or I/O bottlenecks with profilers, flame graphs, and continuous profiling. Use para diagnosticar gargalos de CPU, memória, alocação, bloqueios e I/O de aplicações no servidor com profilers, flame graphs e profiling contínuo."
---

# Profiling de aplicações

Esta skill trata do **código em execução no servidor**. Gargalos de banco ficam em `../database-performance-optimization/SKILL.md`, do navegador em `../frontend-performance-optimization/SKILL.md`, da máquina em `../cross-platform-performance/SKILL.md` e a carga em `../load-and-capacity-testing/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o sintoma e o objetivo mensurável: latência de uma rota, uso de CPU, crescimento de memória, pausas de coleta de lixo ou throughput. Reúna a versão, o runtime, o ambiente, a carga e a janela em que ocorre, e se o problema é reproduzível fora de produção.
2. Estabeleça a linha de base com métricas e traces existentes, conforme `../microservices-observability/SKILL.md`, para localizar o serviço e o tipo de recurso limitado: CPU, memória, bloqueio, espera de I/O ou dependência externa. Só faça profiling depois de saber qual recurso investigar.
3. Escolha a ferramenta do runtime (por exemplo, amostradores de CPU, perfis de alocação e de heap, perfis de bloqueio ou eBPF) e avalie o custo de sobrecarga. Em produção, prefira amostragem de baixo custo e janelas curtas, com autorização, e proteja os dados que perfis e dumps de memória podem conter.

Em **modo somente leitura**, entregue o plano de coleta e os achados com evidências, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o ambiente.

## Parte 2 — Implementação e validação

1. Colete perfis sob carga representativa, com o mesmo cenário repetível, e capture vários perfis para separar ruído de padrão. Para memória, compare heaps em instantes distintos para distinguir crescimento retido de pico transitório.
2. Leia os resultados por custo acumulado, como flame graphs e árvores de chamadas, e identifique funções quentes, alocações excessivas, serialização, expressões regulares caras, contenção de locks, pools esgotados e chamadas bloqueantes em laços. Confirme a hipótese com uma medição direcionada antes de alterar o código.
3. Altere uma coisa por vez, a menor mudança que ataca a causa medida, e repita a coleta nas mesmas condições. Compare latência por percentil, CPU, memória e coleta de lixo antes e depois, com a variação entre execuções, e descarte melhorias que estejam dentro do ruído.
4. Proteja o ganho com testes de regressão de desempenho ou orçamentos no CI e, quando fizer sentido, profiling contínuo com baixo custo e alertas, com acesso restrito aos perfis. Confirme que a correção não alterou a correção funcional com os testes existentes.
5. Registre o diagnóstico: sintoma, evidência, causa, mudança, resultado medido e riscos residuais. Não deixe profilers ou dumps ativos além da janela autorizada e apague os artefatos que contenham dados sensíveis.

## Entrega

Entregue a linha de base, os perfis relevantes (sem dados sensíveis), a causa confirmada, as mudanças, as medições antes e depois e o controle de regressão. Registre cenários e ambientes ainda não medidos.

## Profiling contínuo em produção

1. Confirme se o runtime e a plataforma suportam os tipos de perfil desejados e escolha um backend compatível, como Grafana Pyroscope. Defina amostragem, retenção, acesso e orçamento de recursos antes de implantar. Restrinja acesso aos perfis e mantenha identificadores de usuários e requisições fora dos rótulos.
2. Ative a coleta em um canário. Verifique resolução de símbolos e rótulos de cardinalidade limitada para serviço, ambiente e versão. Confira a entrega dos perfis e compare CPU, memória e latência de cauda com um grupo sem instrumentação sob carga equivalente. Desative ou ajuste a coleta se exceder o limite acordado.
3. Compare perfis de versões com cargas e janelas de amostragem equivalentes. Diferencie ausência de amostras de atividade zero e registre diferenças de volume ou perfil de requisições. Monitore a ingestão e documente evidências, sobrecarga medida, retenção e procedimento para desativar a coleta.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma rota com latência alta sob carga, colete um perfil de CPU em homologação, identifique que a serialização domina o tempo, troque a estratégia de serialização e confirme a queda do p95 em uma nova rodada com a mesma carga.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
