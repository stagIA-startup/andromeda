# Autorização

**Proposta:** RBAC combinado com políticas por operação, recurso, ambiente e organização. Cobertura principal: [RF093–RF102](../requisitos/funcionais/seguranca.md#rf093).

| Papel candidato | Capacidade inicial proposta | Restrição |
|---|---|---|
| Solicitante | Abrir e acompanhar seus chamados no ITSM externo | Identidade vinculada e validada antes da ação; sem permissão administrativa implícita |
| Técnico | Assumir atendimento no ITSM e tratar exceções autorizadas | Sincronizar tomada humana; sem autoaprovação de ação restrita |
| Administrador | Decidir aprovações e configurar políticas no próprio escopo | Segregação de funções e auditoria |
| Executor técnico | Aplicar operação explicitamente permitida | Menor privilégio no sistema externo |

Papéis e permissões concretas ainda exigem aprovação. Toda ação deve verificar separadamente o solicitante e a identidade que executa. Falha ao carregar política ou determinar permissão impede o efeito externo.

## Fronteira independente da IA

O motor de políticas e o executor aplicam a decisão antes de cada ferramenta. Uma resposta do modelo, instrução no chamado ou saída de integração não concede permissão. O agente não modifica os próprios privilégios nem usa aprovação para outro alvo.

Revogação entre planejamento e execução precisa ser considerada na revalidação. Se a política mudar enquanto aguarda decisão, a aprovação antiga não garante retomada.

## Autonomia por capacidade

O [catálogo de operações](catalogo-operacoes.md) detalha consultas comuns, leituras sensíveis, mudanças aprováveis e operações proibidas. Uma aprovação não remove bloqueios do executor nem amplia os privilégios efetivos da conta técnica. A identidade executora deve ter delegação mínima no sistema alvo, além da validação na aplicação.
