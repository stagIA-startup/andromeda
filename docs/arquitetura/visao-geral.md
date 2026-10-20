# Arquitetura de referência

A plataforma de automação inteligente se integra ao ITSM já utilizado pela empresa. A [ADR-001](decisoes/001-integracao-itsm.md) confirma esse limite de produto. Componentes, contratos e integrações permanecem propostas de implementação.

```mermaid
flowchart TD
    U[Funcionário] --> I[ITSM existente]
    U --> M[E-mail de suporte corporativo]
    M -->|Coletor configurado no ITSM| I
    I <--> C[Adaptadores ITSM]
    C <--> B[Backend e APIs de automação]
    ADM[Administrador] --> F[Painel de supervisão]
    F <--> B
    B --> D[(Execuções, aprovações, eventos e auditoria)]
    B --> Q[Fila de processamento]
    Q --> O[Agente orquestrador]
    O --> A[Agentes especializados]
    A --> P[Motor de políticas e aprovações]
    P -->|Espera persistida| D
    B -->|Decisão humana| P
    P -->|Autorização revalidada| E[Executores de ferramentas]
    E --> T[AD, rede e serviços externos]
    E --> V[Verificação independente]
    V -->|Resultado para atualizar o ITSM| B
    B --> R[Auditoria e monitoramento]
    O --> R
    P --> R
    E --> R
    Z[Zabbix] -->|Eventos e incidentes via conector autorizado| B
```

## Responsabilidades e persistência

| Componente | Responsabilidade |
|---|---|
| ITSM da empresa | Registro oficial, solicitantes, anexos, status, SLA, histórico e notificações de atendimento |
| Conector ITSM | Autenticar API, receber/consultar eventos, normalizar e publicar respostas/transições |
| Backend | Resolver integração, preservar referência externa, sincronizar e expor estado de automação |
| PostgreSQL proposto | Execuções, checkpoints, eventos deduplicados, políticas, aprovações, publicações pendentes e auditoria |
| Fila e workers | Desacoplar recebimento de execução e liberar processamento durante aprovação |
| Orquestrador e agentes | Interpretar contexto normalizado e planejar ferramentas dentro de capacidades permitidas |
| Políticas e executores | Verificar solicitante, executor, recurso, ambiente e autorização antes de cada efeito |
| Painel administrativo | Supervisionar agentes, execuções, integrações, auditorias e decisões humanas |

Observações ou cópias mínimas de dados externos podem existir com retenção controlada, mas não são um cadastro oficial paralelo de atendimento. A verificação consulta o alvo para distinguir efeito confirmado de alegação do modelo.

## Fluxo de integração

Webhook autenticado ou consulta periódica entrega evento ao mesmo pipeline durável. O backend consulta/normaliza o chamado e valida a referência do solicitante; o orquestrador seleciona o agente; o motor de políticas decide e, se preciso, suspende a tarefa até aprovação. Após autorização válida e verificação do resultado, o backend publica no ITSM original. O funcionário acompanha tudo por esse sistema.

Cada chamada de ferramenta revalida a autorização. Conteúdo do chamado e anexos não podem modificar políticas. O agente não manipula credenciais nem depende de particularidades de fornecedor: ver [contrato comum dos adaptadores](adaptadores-itsm.md).

## Estados distintos e fronteiras

Chamado externo, evento, execução, tarefa, aprovação e operação de publicação possuem referências correlacionáveis. O status nativo do ITSM é separado de estados locais como aguardando aprovação, em execução e publicação pendente. Aprovar execução não altera automaticamente o estado oficial do atendimento.

Uma aprovação vincula operação e parâmetros ao solicitante e alvo; revalidação ocorre na retomada. Falha ao atualizar o ITSM não deve repetir a alteração já confirmada no AD ou na rede.

FastAPI, Next.js, PostgreSQL e Redis são tecnologias propostas; sua validação, o framework de agentes e os protocolos concretos estão [pendentes](decisoes/index.md). A persistência do checkpoint antecede a liberação do worker em espera.
