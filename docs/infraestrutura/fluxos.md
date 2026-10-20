# Fluxos de integração do laboratório

Os diagramas representam o funcionamento pretendido. Não comprovam integração implantada. A [topologia](rede.md) complementa os fluxos de execução.

## Active Directory e agentes

```mermaid
sequenceDiagram
    participant A as Agente de identidades
    participant P as Motor de políticas
    participant E as Executor AD
    participant D as AD DS em VM
    A->>P: Propor criação ou grupo com alvo e parâmetros
    P->>P: Validar solicitante, executor e aprovação
    alt Autorizado
        P->>E: Operação limitada ao escopo aprovado
        E->>D: Executar com identidade técnica delegada
        E->>D: Consultar estado independentemente
        D-->>E: Conta ou grupo observado
        E-->>A: Resultado verificado e referência da evidência
    else Negado ou pendente
        P-->>A: Não executar; registrar estado
    end
```

## E-mail de suporte → GLPI → automação → GLPI

```mermaid
sequenceDiagram
    participant U as Funcionário de teste
    participant M as E-mail local de testes
    participant G as GLPI externo
    participant C as Conector ITSM
    participant B as Backend
    participant O as Orquestrador e agente
    participant P as Políticas e aprovação
    participant E as Executor
    U->>M: Enviar solicitação sintética
    G->>M: Coletar mensagem por IMAP seguro
    G->>G: Criar chamado oficial
    alt Polling configurado
        C->>G: Consultar alterações paginadas
        G-->>C: Referência e revisão do chamado
    else Webhook disponível e autenticado
        G->>C: Notificar mudança
        C->>G: Consultar chamado e solicitante
    end
    C->>B: Evento e dados normalizados
    B->>B: Persistir, deduplicar e validar identidade
    B->>O: Tarefa com referência externa
    O->>P: Avaliar operação e permissões
    opt Exige aprovação
        P->>P: Persistir espera e decisão administrativa
        Note over B,P: Outros chamados podem avançar
    end
    alt Autorização válida após revalidação
        P->>E: Executar ferramenta controlada
        E-->>B: Resultado verificado
    else Rejeição, falha ou ausência de autorização
        P-->>B: Interromper e encaminhar para humano
    end
    B->>C: Publicação autorizada pendente
    C->>G: Atualizar resposta e estado permitido
    C->>G: Confirmar publicação por consulta
    U->>G: Acompanhar resposta e estado oficial
```

O [roteiro de e-mail local](email-testes.md) dispensa caixa corporativa real. GLPI coleta o e-mail, mantém SLA e notificações, e é a fonte oficial. A plataforma mantém apenas seu estado de execução, correlação e auditoria. Aguardar aprovação não bloqueia outros chamados; falha de API mantém publicação pendente sem repetir uma ferramenta já concluída.

## Zabbix → Alertas → Chamados

```mermaid
flowchart LR
    M[VM Windows ou Linux] --> C[Coleta Zabbix]
    C --> R[Regra e limiar]
    R --> E[Evento de indisponibilidade]
    E --> I[Integração autenticada]
    I --> D[Correlação e deduplicação]
    D --> B[Backend de automação]
    B --> IT[Conector ITSM autorizado]
    IT --> G[Chamado oficial no GLPI]
    B --> O[Orquestrador e agente de monitoramento]
    O --> H[Diagnóstico ou intervenção humana]
```

Ausência de amostras não comprova recuperação. O evento precisa preservar identificador e horário de observação; hipóteses do agente não equivalem a causa raiz confirmada.

## Aprovação administrativa

```mermaid
flowchart TD
    T[Tarefa restrita] --> P[Política exige aprovação]
    P --> C[Persistir checkpoint e liberar worker]
    C --> A[Administrador no painel Next.js]
    A --> D{Decisão autenticada}
    D -->|Rejeitar| N[Registrar e não executar]
    D -->|Aprovar| R[Revalidar política, escopo e identidade]
    R --> V{Ainda válida?}
    V -->|Não| N
    V -->|Sim| E[Executor autorizado]
    E --> O[Consultar efeito no alvo]
    O --> L[Auditar e responder]
    C -.-> B[Outro chamado independente continua]
```

Tempo de validade, expiração e responsáveis precisam ser aprovados. Nenhuma ausência de resposta autoriza execução. Ver [política de aprovações](../seguranca/aprovacoes.md).
