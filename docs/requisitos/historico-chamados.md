# Revisão arquitetural dos requisitos de chamados

Revisão documental de **20/10/2026**, motivada pela decisão de que a plataforma automatiza atendimentos em ITSM existentes. Ver [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md).

RF001–RF015 e CT-RF001–CT-RF015 foram preservados. Os títulos e critérios foram revisados para remover a interpretação de um ITSM próprio. Todos continuam **Propostos** e seus testes **planejados, não executados**. O registro abaixo preserva o significado anterior apenas como histórico, sem mantê-lo como escopo vigente.

| ID | Título anterior, substituído | Escopo vigente |
|---|---|---|
| [RF001](funcionais/chamados.md#rf001) | Permitir que usuários abram chamados de suporte técnico | Receber novos chamados de um ITSM externo |
| [RF002](funcionais/chamados.md#rf002) | Permitir consultar o andamento dos chamados | Consultar chamado externo e estado da automação |
| [RF003](funcionais/chamados.md#rf003) | Permitir adicionar descrições, categorias, prioridades e anexos | Normalizar conteúdo, solicitantes e anexos do ITSM |
| [RF004](funcionais/chamados.md#rf004) | Classificar automaticamente chamados utilizando IA | Classificar chamados externos com IA |
| [RF005](funcionais/chamados.md#rf005) | Encaminhar chamados para agentes especializados | Encaminhar automações de chamados a agentes especializados |
| [RF006](funcionais/chamados.md#rf006) | Permitir que a IA responda solicitações e dúvidas | Publicar respostas da IA no ITSM original |
| [RF007](funcionais/chamados.md#rf007) | Atualizar automaticamente o status dos chamados | Sincronizar estados com o ITSM externo |
| [RF008](funcionais/chamados.md#rf008) | Encerrar chamados após conclusão e confirmação, conforme política | Solicitar resolução ou encerramento no ITSM conforme política |
| [RF009](funcionais/chamados.md#rf009) | Permitir reabrir chamados | Reconhecer reabertura no ITSM e reavaliar a automação |
| [RF010](funcionais/chamados.md#rf010) | Manter histórico completo de interações e alterações | Correlacionar histórico externo e auditoria da automação |
| [RF011](funcionais/chamados.md#rf011) | Permitir que técnicos assumam chamados manualmente | Transferir atendimento ao técnico no ITSM |
| [RF012](funcionais/chamados.md#rf012) | Permitir configurar prioridades e SLA | Consumir prioridades e SLA definidos no ITSM |
| [RF013](funcionais/chamados.md#rf013) | Notificar usuários sobre mudanças de status | Usar notificações e canais do ITSM para informar o usuário |
| [RF014](funcionais/chamados.md#rf014) | Identificar chamados duplicados ou relacionados | Deduplicar eventos e correlacionar chamados relacionados |
| [RF015](funcionais/chamados.md#rf015) | Integrar sistemas externos de chamados por API ou webhook | Integrar ITSM por adaptadores com webhook e consulta periódica |

## Consequências para rastreabilidade

- Critérios, pré-condições, dependências e evidências desses quinze RFs foram reescritos para o contrato ITSM. Resultados antigos, se surgirem, precisam de nova avaliação; não comprovam o escopo revisado.
- RF014 passa de Could para **Must** sugerido porque deduplicar eventos é necessário para segurança da integração; a sugestão de chamados relacionados continua expansão opcional.
- RF071 continua existindo como visão administrativa de chamados externos vinculados a execuções. RF045 representa criação de incidente no ITSM via conector ou integração externa autorizada, sem cadastro de atendimento local.
- A matriz mantém todos os 122 identificadores; os demais critérios técnicos não afetados permanecem válidos. Nenhum conector é declarado implementado por esta revisão.
