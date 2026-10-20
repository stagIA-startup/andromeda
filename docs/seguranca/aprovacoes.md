# Aprovações humanas

**Proposta:** ações críticas dependem de decisão administrativa válida. Cobertura: [RF025](../requisitos/funcionais/identidades.md#rf025), [RF039](../requisitos/funcionais/rede.md#rf039), [RF057–RF059](../requisitos/funcionais/multiagentes.md#rf057) e [RF074–RF076](../requisitos/funcionais/painel.md#rf074).

## Pedido e decisão

O pedido apresenta operação, solicitante, agente, alvo, parâmetros, risco e justificativa. A decisão identifica aprovador, horário e justificativa exigida para rejeições e exceções. Duração de validade e tratamento de ausência de resposta serão definidos pela equipe; ausência de resposta nunca significa autorização.

A tarefa persiste checkpoint e libera capacidade de processamento. A notificação só direciona ao painel autenticado; recebê-la não concede poder de aprovação.

## Retomada

Antes de chamar a ferramenta, verificar identidade, política vigente, correspondência de escopo, validade e ausência de rejeição, revogação ou cancelamento. Mudança de parâmetros exige nova avaliação e, se necessário, novo pedido. Decisões concorrentes não podem produzir execução duplicada.

## Verificação planejada

Aprovar um pedido válido, rejeitar outro, tentar reutilizar autorização para outro alvo e revogar permissão antes da retomada. Em paralelo, comprovar que outro chamado independente avança. Ver [diagramas dos fluxos](../arquitetura/fluxos.md).

## Plano aprovado e tratamento manual

Vincular a decisão autenticada à revisão do plano, alvo, parâmetros, solicitante, escopo e validade. Mudança relevante exige nova avaliação; execução parcial ou resultado incerto não autoriza reiniciar o plano inteiro.

O painel deve distinguir autorizar execução automática, encaminhar para execução manual e rejeitar. Encaminhamento manual suspende etapas automáticas e exige evidência própria de conclusão; não significa que a ferramenta executou. Detalhes no [ciclo de execução](../arquitetura/execucao-controlada.md).
