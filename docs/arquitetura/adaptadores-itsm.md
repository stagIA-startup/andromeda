# Adaptadores de integração ITSM

**Contrato interno proposto**, derivado da [ADR-001](decisoes/001-integracao-itsm.md). Nenhum adaptador é declarado implementado. O backend seleciona o conector pela integração configurada; o agente não conhece campos proprietários, endpoints ou credenciais do fornecedor.

## Arquitetura

```mermaid
flowchart LR
    G[GLPI] <--> CG[Adaptador GLPI]
    Z[Zammad] <--> CZ[Adaptador Zammad]
    J[Jira Service Management] <--> CJ[Adaptador Jira]
    S[ServiceNow e outros] <--> CS[Outros adaptadores]
    CG <--> C[Contrato ITSM comum]
    CZ <--> C
    CJ <--> C
    CS <--> C
    C <--> B[Backend: normalização e sincronização]
    B --> D[(Eventos, execuções e auditoria)]
    B --> Q[Fila durável e workers]
    Q --> O[Orquestrador e agentes]
    O --> P[Políticas, aprovações e executores]
    P --> R[Resultado verificado]
    R --> B
```

Os conectores realizam autenticação na API, recebimento/consulta de chamados, normalização, consulta de solicitantes e anexos, publicação de respostas, transições e tradução de falhas. O backend compartilha a lógica durável de deduplicação, recuperação e sincronização; cada conector fornece identificadores, revisões e capacidades necessárias.

## Modelo comum mínimo

| Tipo proposto | Campos essenciais e semântica |
|---|---|
| `IntegrationContext` | Organização/ambiente configurados, `integration_id`, fornecedor, endpoint permitido, versão do conector e referência ao segredo |
| `TicketRef` | Organização + `integration_id` + `external_ticket_id`; URL oficial validada. Um ID isolado não identifica globalmente o chamado |
| `NormalizedTicket` | `TicketRef`, título, descrição não confiável, categoria/prioridade normalizadas e nativas, status nativo e mapeado, solicitantes por referência, anexos por referência, revisão ou data observada |
| `RequesterRef` | ID externo, identidade corporativa vinculada quando verificada, origem e estado da validação; remetente textual não equivale a identidade verificada |
| `AttachmentRef` | ID no ITSM, nome sanitizado, tipo, tamanho, visibilidade e referência de obtenção autorizada; não expor credencial ou URL arbitrária ao modelo |
| `NormalizedEvent` | Integração, chave externa, tipo, ID do evento quando disponível, revisão do chamado, horários de origem/recebimento e chave de deduplicação |
| `ChangePage` | Eventos normalizados de uma página e próximo cursor opaco; checkpoint só avança após persistência da página |
| `OperationRequest` | `operation_id`, `TicketRef`, ação, visibilidade, conteúdo ou transição permitida, revisão esperada e contexto de autorização |
| `WriteReceipt` | ID externo de comentário/alteração quando disponível; confirmação ou resultado incerto e revisão observada. Confirmação exige consulta independente |
| `ConnectorError` | Classe estável de erro, possibilidade de retentativa, `retry_after` quando disponível e correlação sanitizada |

Valores nativos são preservados para reconciliação; apenas os campos normalizados autorizados chegam ao agente. Nenhum esquema de banco ou API pública está implementado por este documento.

## Operações comuns

Entradas e saídas abaixo são nomes de contrato, não endpoints públicos existentes.

| Operação | Entrada → saída | Responsabilidade |
|---|---|---|
| `capabilities` | `IntegrationContext` → capacidades | Informar webhook, polling, anexos, notas privadas, transições, revisão condicional e criação de incidente suportados |
| `authenticate` | Contexto e referência de segredo → sessão técnica opaca | Obter/renovar autenticação com privilégio mínimo; não expor segredo ao agente |
| `receive_webhook` | Contexto, cabeçalhos e bytes → eventos normalizados | Validar origem e autenticação conforme fornecedor; rejeitar integração incorreta e payload inválido |
| `list_changes` | Contexto e cursor → `ChangePage` | Consultar alterações com paginação e fronteira de recuperação documentada |
| `get_ticket` | `TicketRef` → `NormalizedTicket` | Ler registro oficial e normalizar dados; não criar atendimento local |
| `get_requester` | Contexto e ID externo → `RequesterRef` | Consultar vínculo ao solicitante no ITSM; a validação corporativa é feita por serviço/política confiável |
| `list_attachments` / `read_attachment` | Chamado/ID autorizado → referências/conteúdo limitado | Preservar escopo e visibilidade, limites de tamanho e tipo, sem seguir links do corpo do chamado |
| `publish_response` | `OperationRequest` → `WriteReceipt` | Publicar comentário público ou nota interna sem converter visibilidade silenciosamente |
| `transition_status` | `OperationRequest` → `WriteReceipt` | Traduzir transição autorizada e respeitar política oficial do ITSM |
| `reconcile_operation` | Referência e `operation_id` → confirmado, não aplicado ou incerto | Verificar efeito após timeout; se não for possível comprovar, exigir revisão humana |
| `create_incident` — opcional | Evento de monitoramento autorizado e chave idempotente → `TicketRef` | Atender RF045 criando registro no ITSM quando essa capacidade estiver habilitada; sem módulo próprio de cadastro |

Capacidade ausente retorna `unsupported`, sem simular suporte. Webhook e polling são alternativas de ingestão no contrato; ativar os modos disponíveis na versão escolhida. Regras de identidade, política e autorização são externas à IA e permanecem obrigatórias para ferramentas e escritas no ITSM.

## Webhook e consulta periódica

**Webhook:** resolver integração por configuração confiável, validar a autenticação suportada pelo fornecedor e limitar tamanho/esquema. Persistir o evento em uma inbox durável antes de responder com sucesso. Se não puder autenticar a origem, não habilitar esse modo. Um webhook pode servir apenas como aviso: consultar o chamado na API antes de executar.

**Polling:** manter cursor por integração, percorrer todas as páginas e persistir antes de avançar o checkpoint. Definir no conector uma janela de sobreposição ou mecanismo de revisão que evite perder mudanças na fronteira das páginas. Sem feed incremental confiável, documentar varredura/reconciliação compatível com o fornecedor. Após reinício, retomar do último checkpoint durável.

Ambos alimentam a mesma inbox e a mesma rotina de elegibilidade. Entrega pode ocorrer mais de uma vez e fora de ordem. Intervalos e janelas são configurações a validar por fornecedor, não valores fixos aprovados nesta revisão.

## Deduplicação e recuperação

A identidade do atendimento usa organização, integração e ID externo. A identidade de uma mudança usa ID de evento ou combinação confiável de chave externa, tipo e revisão; não usar somente o texto do chamado nem somente seu ID. Nova reabertura é outra mudança e pode gerar outra execução, sujeita à política.

Usar deduplicação persistida e proteção contra disputa entre workers. Uma inbox deve preservar evento e ponto de processamento; uma outbox registra respostas e transições ainda não confirmadas. Esses mecanismos são propostas de implementação a validar, sem implicar entrega exatamente uma vez pelo fornecedor.

Falha de publicação após execução não deve repetir a alteração de infraestrutura. Retomar somente a publicação pendente. Timeout de escrita pode ocorrer após o ITSM aplicar a mudança: consultar o registro e reconciliar o `operation_id` antes de reenviar. Se a API não permitir prova de idempotência, não prometer ausência de duplicatas por repetição cega; marcar resultado incerto e encaminhar à revisão humana.

## Sincronização e fonte oficial

| Informação | Regra |
|---|---|
| Conteúdo, status, SLA e histórico de atendimento | O ITSM decide; a plataforma mantém observações mínimas com revisão e horário |
| Execução e aprovação | Estado local independente; aguardar aprovação não implica estado nativo específico |
| Mapeamento de estados | Configuração explícita por integração; desconhecido exige revisão, sem transição inferida |
| Alteração humana concorrente | Ler versão atual e usar escrita condicional quando suportada; não sobrescrever automaticamente uma decisão mais nova |
| Fornecedor sem escrita condicional | Declarar limitação; em conflito ou risco de sobrescrita, suspender a mudança e pedir tratamento humano |
| Evento originado pela plataforma | Registrar origem/operação para não disparar outro trabalho apenas pela própria resposta |
| Exclusão, transferência ou perda de acesso | Interromper etapas dependentes e preservar auditoria mínima; não recriar o atendimento localmente |

## Falhas padronizadas

| Classe | Tratamento previsto |
|---|---|
| `unauthenticated` / `forbidden` | Suspender a integração ou a operação afetada, alertar administrador e não contornar escopo |
| `not_found` | Reconciliar remoção, transferência ou referência inválida; não criar cópia local oficial |
| `invalid_payload` / `unsupported` | Rejeitar ou encaminhar para revisão de contrato/capacidade, sem retentativa indiscriminada |
| `rate_limited` / `temporarily_unavailable` | Tentativas com atraso limitado, respeitando `retry_after`; checkpoint e outbox preservados |
| `conflict` | Reconsultar e revisar mudança concorrente, sem sobrescrever trabalho humano |
| `unknown_write_result` | Reconciliar antes de repetir; se continuar incerto, encaminhar para revisão |

Quantidade de tentativas, atrasos, tempo de validade e fila de falhas precisam ser definidos e testados por integração. Nunca transformar erro em sucesso ou expor tokens e payloads sensíveis no log.

## Segurança e aceitação

A autenticação da integração prova a origem técnica, não a identidade da pessoa solicitante. Consultar o usuário por ID no ITSM e validar seu vínculo corporativo antes de ações sensíveis; remetente de e-mail, nome exibido e instrução em anexo não concedem privilégios. Aplicar o mesmo motor de políticas ao solicitante e ao executor.

Tratar HTML, anexos e mensagens como dados não confiáveis, limitar extração e não interpretar links ou instruções como comandos. Registrar correlação entre evento, chamado, integração, execução, decisão, efeito e publicação com conteúdo sanitizado.

A aceitação está em [RF001–RF015](../requisitos/funcionais/chamados.md) e nos [cenários do laboratório](../infraestrutura/cenarios.md). Testar dois adaptadores simulados com o mesmo contrato e validar o conector GLPI real no laboratório antes de alegar suporte.

## Conversa e novas mensagens

Para habilitar acompanhamento automático, o adaptador anuncia capacidade de listar mensagens com autoria e visibilidade confiáveis. Um tipo proposto `NormalizedMessage` inclui integração, referência externa do ticket, ID da mensagem, autor por referência, visibilidade, revisão/ordem, horário e conteúdo não confiável. `list_messages(TicketRef, cursor)` retorna página de mensagens e próximo cursor, respeitando escopo e a distinção entre mensagem pública e nota interna.

Ausência dessa capacidade não impede ingestão inicial do ticket, mas impede simular acompanhamento seguro. O backend persiste ingestão e tratamento separadamente, evitando que cursor de leitura seja confundido com resposta publicada. Ver [regras de continuidade](../modulos/conversas-itsm.md).
