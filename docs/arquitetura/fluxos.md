# Fluxos propostos

## Do ITSM ao resultado no mesmo chamado

```mermaid
flowchart TD
    U[Funcionário] --> I[Abrir chamado no ITSM existente]
    U --> M[Enviar e-mail de suporte]
    M --> C[Coletor do ITSM cria o chamado]
    C --> I
    I --> E[Webhook autenticado ou consulta periódica]
    E --> B[Conector e backend: normalizar e deduplicar]
    B --> ID[Validar identidade do solicitante]
    ID --> O[Orquestrador seleciona agente]
    O --> P[Planejar e verificar políticas]
    P --> D{Decisão}
    D -->|Negada| H[Intervenção humana e auditoria]
    D -->|Exige aprovação| A[Persistir espera; liberar worker]
    A --> R{Aprovação válida após revalidação?}
    R -->|Não| H
    R -->|Sim| X[Executar ferramenta controlada]
    D -->|Permitida| X
    X --> V{Efeito verificado?}
    V -->|Não ou incerto| H
    V -->|Sim| S[Registrar resultado e publicação pendente]
    S --> W[Conector atualiza resposta e estado autorizado no ITSM]
    H --> W
    W --> K[Confirmar publicação na API]
    K --> F[Usuário acompanha no ITSM original]
```

O ITSM é a fonte oficial. Recusa ou falha gera atualização sanitizada/encaminhamento quando permitido, sem inventar sucesso. Se a API estiver indisponível, a publicação continua pendente; a operação de infraestrutura já verificada não é repetida. Estados locais e externos são separados, conforme o [contrato dos adaptadores](adaptadores-itsm.md).

## Aprovação sem bloquear outros atendimentos

```mermaid
sequenceDiagram
    participant O as Orquestrador
    participant P as Políticas
    participant D as Persistência e fila
    participant A as Administrador
    participant E as Executor
    O->>P: Avaliar operação A
    P-->>O: Exige aprovação
    O->>D: Salvar checkpoint e pedido A
    Note over O,D: Worker liberado; chamado B pode avançar
    D-->>A: Notificar pedido pendente
    A->>P: Aprovar ou rejeitar com identidade e escopo
    alt Rejeição
        P->>D: Registrar rejeição sem execução
    else Aprovação
        P->>D: Registrar decisão e sinalizar retomada
        D->>O: Recuperar tarefa A
        O->>P: Revalidar autorização e política vigente
        alt Autorização válida
            P-->>E: Permitir operação específica
            E->>D: Registrar resultado e verificação
        else Autorização inválida
            P->>D: Bloquear e encaminhar para humano
        end
    end
```

Prazos de aprovação, notificações e expiração ainda serão definidos. Cancelamento e revogação antes da execução impedem a retomada. Se uma ferramenta já alterou o recurso, interromper o fluxo não garante reversão automática.
