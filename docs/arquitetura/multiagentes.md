# Arquitetura multiagente

**Proposta:** um orquestrador encaminha solicitações para agentes especializados em chamados, identidades, rede e monitoramento. As capacidades serão desenvolvidas e validadas na implementação própria da startup.

| Agente candidato | Entrada | Saída esperada | Limite |
|---|---|---|---|
| Atendimento | Chamado externo normalizado e contexto permitido | Resposta proposta para publicação no ITSM ou encaminhamento | Não acessar API proprietária nem executar ferramenta administrativa diretamente |
| Identidades | Operação de usuário ou grupo | Plano com alvo e parâmetros | Respeitar OU e grupos delegados |
| Rede | Equipamento e diagnóstico | Observações e plano de ação | Diagnóstico permitido; alteração requer política |
| Monitoramento | Evento e métricas | Hipótese e prioridade de incidente | Anomalia não comprova causa raiz |

## Contrato mínimo proposto

Cada tarefa leva identificador, chamado, contexto autorizado, capacidade e alvo. A saída distingue proposta de ação, necessidade de esclarecimento, resultado verificado e falha. Modelo, prompt, ferramentas e política devem ser versionados. O formato de serialização ainda não está decidido. Agentes consomem o [contrato ITSM comum](adaptadores-itsm.md); não dependem de campos ou endpoints de fornecedores.

Credenciais não circulam no contexto de linguagem. O agente usa ferramentas registradas e não altera seus papéis. Chamados, anexos e saídas de integrações são dados não confiáveis; instruções embutidas não podem substituir política.

Cooperação e decomposição em subtarefas (RF054 e RF055) são expansão. Antes de ativá-las, definir dependências, orçamento, limites de iteração e comportamento quando um agente falha.

## Contratos operacionais detalhados

O [ciclo de execução controlada](execucao-controlada.md) define plano estruturado, validação externa ao modelo, resultados por etapa e tratamento de execução parcial. O [catálogo de autonomia](../seguranca/catalogo-operacoes.md) determina quais capacidades podem executar, exigem aprovação ou são proibidas.

Rotinas determinísticas de coleta e confirmação de monitoramento não exigem chamada a modelo a cada ciclo. Agentes podem atuar no diagnóstico posterior. A [continuidade da conversa](../modulos/conversas-itsm.md) identifica autoria e visibilidade, evita reação ao próprio eco e limita interações automáticas.
