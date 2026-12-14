---
name: frontend-file-upload-experience
description: "Use when building client-side file selection, previews, per-file progress, cancellation, and upload recovery. Use para implementar seleção de arquivos, prévia, progresso individual, cancelamento e retomada de uploads na interface."
---

# Upload de arquivos na interface

## Parte 1 — Leitura e planejamento

Mapeie arquivos aceitos, limites, seletores, contratos de transporte e suporte à retomada. Defina o ciclo de cada arquivo e diferencie envio concluído de aceite no servidor. Em modo somente leitura, entregue o plano da interação e dos estados.

## Parte 2 — Implementação e validação

1. Ofereça um seletor acessível e uma área opcional para soltar arquivos. Valide problemas evidentes no cliente e mantenha a validação final no servidor. Mostre nome, tamanho, erros acionáveis e prévia quando apropriada. Libere URLs de prévia ao remover arquivos ou desmontar o componente.
2. Identifique arquivos por ID estável e registre estados de fila, envio, processamento, conclusão, falha e cancelamento. Limite concorrência e exiba progresso quando o transporte o informar. Permita cancelar e tentar novamente por arquivo. Só retome após confirmar no provedor o deslocamento ou as partes gravadas e concilie resultados incertos antes de repetir.
3. Preserve os anexos concluídos e impeça que tentativas antigas sobrescrevam o estado atual. Limpe estados da conta ao sair e siga a política de limpeza do servidor. Teste resultados mistos, sessão expirada, corrida com cancelamento, nova tentativa após desconexão e uso por teclado. Entregue a implementação, as regras de estado e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Envie cinco anexos, cancele um, repita somente o que falhou e confira que os três concluídos continuam disponíveis.

- [file-upload-and-object-storage](../file-upload-and-object-storage/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre pendências.
