# Painel administrativo

**Estado:** proposto. Cobertura: [RF069–RF090](../requisitos/funcionais/painel.md#rf069).

O frontend próprio da plataforma será a interface de trabalho do administrador. Ele mostrará os chamados externos que a IA está recebendo, classificando e processando, os agentes responsáveis, as etapas de execução e as operações que aguardam autorização. A decisão de manter o atendimento oficial no ITSM não elimina esse painel.

## Áreas propostas

| Área | Informação ou ação | Controle esperado |
|---|---|---|
| Operação | Lista de chamados externos em automação, classificação, agente, etapas e resultado | Consulta limitada ao escopo do operador e link ao ITSM oficial |
| Aprovações | Operação, alvo, parâmetros e justificativa | Aprovar ou rejeitar com identidade autenticada |
| Agentes | Habilitação, configuração e métricas | Versão e alteração auditada |
| Integrações | Endpoints e referências a segredos | Nunca devolver o segredo bruto |
| Auditoria | Eventos, falhas e tentativas | Filtros e exportação autorizados |
| Consumo | Tokens e custos estimados | Modelo e referência de preço identificados |

A autorização deve ocorrer no backend: ocultar um botão não substitui a recusa de uma chamada de API. Uma decisão de aprovação já tomada não pode ser sobrescrita por concorrência.

## Acompanhamento e autorização pelo frontend

1. O painel apresenta os chamados recebidos do ITSM para automação, com identificador externo e origem.
2. O administrador acompanha a classificação atribuída ou pendente, o agente selecionado e o andamento da execução. Classificação e estado da automação são apresentados separadamente do status oficial do ITSM.
3. Quando uma operação exige supervisão, o painel exibe o pedido pendente com plano, alvo, parâmetros, justificativa, impacto e limitações de reversão aplicáveis.
4. O administrador autorizado aprova, rejeita ou encaminha a execução para tratamento manual, conforme a política.
5. O backend registra a decisão autenticada e revalida a autorização antes de liberar a ferramenta. O painel mostra as etapas seguintes, eventual falha e o resultado verificado.
6. O resultado é publicado no ITSM original; a interface administrativa distingue execução concluída de publicação ainda pendente.

A permissão é específica à operação ou ao plano apresentado. Uma ação que exige aprovação humana pode ser autorizada por administrador elegível; uma operação proibida pelo catálogo continua bloqueada. Ver [aprovações](../seguranca/aprovacoes.md) e [catálogo de autonomia](../seguranca/catalogo-operacoes.md).

## Limite do painel

O painel serve para supervisionar agentes, acompanhar execuções, configurar integrações, consultar auditorias e aprovar operações. Não oferece um sistema ITSM completo de abertura, atendimento, SLA e notificações ao funcionário. Status externos aparecem como observações com origem/horário, separados do estado local da execução.

## Verificação planejada

Comparar indicadores com conjunto conhecido de chamados e execuções. Testar usuário sem privilégio, sessão expirada, aprovação concorrente, tarefa cancelada e integração sem acesso. Não há interface implementada neste repositório; `sombrero` é o repositório proposto para esse trabalho.

Incluir um chamado sintético recebido do ITSM: verificar sua aparição no painel, a classificação, o agente e as etapas; manter uma operação pendente e comprovar que ela não executa antes da decisão; aprovar no frontend e conferir a identidade do aprovador, a revalidação, o efeito no alvo e a atualização do mesmo chamado externo. Repetir com rejeição e com administrador sem permissão. Todos esses testes permanecem planejados.
