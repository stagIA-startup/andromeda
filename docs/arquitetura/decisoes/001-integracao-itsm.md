# ADR-001 — Automação integrada a ITSM externos

| Campo | Registro |
|---|---|
| Estado | Aceita por decisão explícita da equipe nesta revisão documental |
| Data | 20/10/2026 |
| Escopo | Responsabilidade do produto e fonte oficial dos chamados |
| Implementação | Não demonstrada; conectores e critérios continuam propostos |

## Contexto

Empresas já utilizam sistemas ITSM para registrar atendimento, receber e-mails, aplicar SLA, notificar funcionários e manter histórico. Reproduzir esse conjunto desviaria o produto da automação inteligente e imporia migração de ferramenta aos clientes.

## Decisão

A plataforma é uma camada de automação com agentes, ferramentas controladas, políticas, aprovação humana e auditoria. O ITSM existente é a **fonte oficial do atendimento**. O funcionário abre e acompanha chamados no sistema da empresa ou envia e-mail para uma caixa coletada por esse ITSM, quando configurado.

A plataforma recebe eventos por webhook ou consulta periódica, consulta o registro externo, normaliza dados e executa somente tarefas autorizadas. Resultados, respostas e transições são publicados de volta no mesmo ITSM por um contrato comum de adaptadores. O painel próprio supervisiona agentes, execuções, integrações, auditoria e aprovações.

## Frontend próprio e painel do administrador

**Haverá um frontend próprio da plataforma**, destinado à operação e à supervisão administrativa da IA. Ele exibirá os chamados externos recebidos para automação, sua classificação, o agente responsável, as etapas de processamento e as ações aguardando autorização. O administrador poderá consultar o contexto necessário e aprovar ou rejeitar operações que não podem ser executadas de forma autônoma.

| Interface | Público e função |
|---|---|
| ITSM existente da empresa | Funcionário abre e acompanha o atendimento; mantém o registro oficial, o histórico, o SLA e as notificações |
| Frontend próprio da plataforma | Administrador acompanha chamados processados/classificados pela IA, supervisiona agentes e execuções, configura integrações, consulta auditoria e decide aprovações |

A aprovação no painel autoriza uma operação ou plano identificado, com alvo, parâmetros e escopo apresentados. O backend autentica o administrador, aplica a política e revalida as condições antes da execução. Essa decisão não corresponde a conceder poderes genéricos à IA. A arquitetura do frontend continua proposta, sem implementação demonstrada neste repositório.

## Fonte dos dados

| Domínio | Fonte oficial |
|---|---|
| Chamado, solicitante no atendimento, anexos, comentários, status, SLA e notificações | ITSM externo |
| Execução, checkpoints, políticas, aprovações, deduplicação, tentativas e auditoria da automação | Plataforma |
| Identidade corporativa e permissão sobre o recurso | Provedores e políticas autorizados; não inferir pelo texto do chamado |

Cópias mínimas de contexto e observações externas podem apoiar execução e auditoria, com finalidade e retenção definidas. Elas não constituem um sistema oficial paralelo de atendimento.

## Consequências

- O frontend administrativo próprio faz parte do produto. A abertura e o acompanhamento do atendimento pelo funcionário permanecem no ITSM existente, sem um segundo sistema completo de atendimento, motor próprio de SLA ou substituição das notificações do ITSM.
- GLPI, Zammad, Jira Service Management, ServiceNow e outros fornecedores são alvos de integração **propostos**, sem suporte implementado declarado.
- GLPI é o ITSM externo candidato para o MVP de laboratório. E-mail é coletado por ele; recebimento direto de e-mail pela IA é alternativa futura fora do fluxo principal.
- Adaptadores encapsulam particularidades de API, autenticação e estados; agentes consomem o contrato normalizado.
- RF001–RF015 mantêm IDs com escopo revisado e rastreabilidade no [histórico](../../requisitos/historico-chamados.md).
- Idempotência, recuperação e sincronização exigem validação por fornecedor; não há garantia presumida de entrega exatamente uma vez.

## Decisões ainda pendentes

Selecionar versões e APIs, autenticação, capacidades de webhook, mapeamentos de estado e identidade, intervalos de consulta, limites de tentativas e retenção. O [contrato dos adaptadores](../adaptadores-itsm.md) é uma proposta para implementação e revisão.
