# Orquestrador

**Proposta:** coordenar o ciclo de automação vinculado ao chamado externo, sem assumir a autoridade do motor de políticas nem executar comandos livres produzidos pelo modelo.

## Processamento

1. Receber tarefa persistida com referência externa e recuperar contexto normalizado do conector ITSM e identidade validada.
2. Identificar intenção e capacidade; ambiguidade exige esclarecimento ou triagem humana.
3. Selecionar agente habilitado e registrar a escolha.
4. Submeter plano e parâmetros ao motor de políticas.
5. Persistir espera por aprovação e liberar o worker quando necessário.
6. Após evento de decisão, recuperar checkpoint e revalidar política e identidade antes de executar.
7. Verificar efeito e registrar resultado; solicitar ao backend/conector publicação ou encaminhamento no ITSM original. Publicação pendente não reinicia ferramenta já concluída.

## Concorrência e recuperação

Tarefas independentes podem avançar enquanto uma aguarda aprovação. Operações sobre o mesmo alvo exigem proteção contra conflito a definir na implementação. Mensagens reentregues não equivalem a nova autorização.

Timeout externo pode ocorrer após a alteração no alvo: o estado deve ser marcado incerto e reconciliado por consulta antes de repetir. Falha permanente, rejeição, cancelamento ou permissão revogada impedem novas etapas. Retentativas são limitadas e não repetem ações irreversíveis sem verificar o estado.

Veja [RF051 a RF068](../requisitos/funcionais/multiagentes.md#rf051) e os [fluxos](fluxos.md).

## Plano, conversa e retomada

Seguir o [contrato de execução controlada](execucao-controlada.md): persistir plano/revisão, vincular aprovação, validar cada etapa e registrar efeito confirmado, falha ou incerteza. Execução parcial suspende etapas restantes e dependentes, sem interromper outros chamados independentes nem repetir efeitos na retomada.

Nova mensagem no ticket precisa seguir as [regras de conversa ITSM](../modulos/conversas-itsm.md). Mudança de alvo ou parâmetro durante aprovação exige nova avaliação; eco da integração, nota privada ou evento repetido não é uma nova solicitação autorizada.
