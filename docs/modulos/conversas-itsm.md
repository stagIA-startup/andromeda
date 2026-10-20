# Continuidade da conversa no ITSM

**Proposta de comportamento**, detalhando RF003–RF011, RF014–RF015, RF062 e RF067. O atendimento continua no ITSM da empresa; esta página define quando uma nova mensagem pode retomar a automação. O frontend administrativo próprio acompanha a classificação, o processamento e as aprovações; a conversa do funcionário permanece nos canais do ITSM.

## Mensagem, autoria e elegibilidade

O adaptador deve fornecer referência da mensagem, ticket e integração, autoria identificável, visibilidade, ordem/revisão e vínculo ao solicitante. Capacidade de ler mensagens, identificar autor e distinguir nota privada precisa ser validada por fornecedor; se não estiver disponível de forma confiável, não habilitar retomada automática da conversa.

| Evento recebido | Comportamento candidato |
|---|---|
| Nova mensagem pública de solicitante validado | Reavaliar o contexto permitido e a política; pode gerar resposta ou nova tarefa elegível |
| Mensagem do próprio agente ou eco da integração | Registrar correlação, sem iniciar outra interação por causa da própria resposta |
| Nota privada ou interna | Respeitar visibilidade; não divulgar ao funcionário nem tratar como nova mensagem pública |
| Mensagem de técnico ou tomada humana | Atualizar contexto e, quando aplicável, suspender automação conflitante; não responder como se fosse solicitação do funcionário |
| Autor desconhecido, outro solicitante sem vínculo ou identidade divergente | Exigir verificação ou triagem; não conceder acesso pelo conteúdo da mensagem |
| Mensagem repetida, antiga ou fora de ordem | Deduplicar e reconciliar sem repetir efeitos nem regredir estado |

Uma nova mensagem legítima não equivale a aprovação. Texto, links e anexos continuam sendo dados não confiáveis. O autor no ITSM precisa de vínculo de identidade e permissões apropriadas para a operação solicitada.

## Ponto de acompanhamento e concorrência

Persistir, por integração e ticket, a posição de leitura e os IDs/revisões já tratados. Cursor de ingestão não é prova de resposta concluída: só avançar o estado de tratamento da mensagem depois de registrar seu encaminhamento ou resultado durável. Se a publicação falhar, manter a resposta pendente sem consumir novamente uma chamada ao modelo apenas por reentrega.

Serializar ou proteger contra conflito as atualizações da conversa do mesmo ticket. O mecanismo concreto de concorrência será definido na implementação. Mensagens simultâneas precisam ser ordenadas/reconciliadas, sem disparar duas execuções do mesmo trabalho.

Ao montar contexto, manter autoria e visibilidade, limitar volume e selecionar somente dados necessários. Não enviar todo o histórico ou notas internas ao modelo por padrão. Registrar a revisão de contexto usada na decisão; nenhum segredo deve aparecer no prompt ou na resposta.

## Enquanto aguarda aprovação ou esclarecimento

Uma mensagem nova no ticket pendente deve atualizar o contexto e notificar o responsável. Se modificar alvo, parâmetros, identidade ou objetivo, invalidar a elegibilidade do plano antigo e exigir nova avaliação; não retomar com aprovação desatualizada. Uma mensagem que apenas pergunta pelo andamento pode receber informação de estado permitida, sem executar ferramentas administrativas.

Quando faltarem dados, solicitar esclarecimento pelo próprio ITSM. Não presumir OU, grupo, equipamento ou permissão a partir de uma mensagem ambígua. A política deve definir quando a tarefa expira ou é encaminhada para atendimento humano; ausência de resposta nunca autoriza execução.

## Limites para evitar ciclos

Definir por organização/integração limites de interações automáticas, duração total, chamadas ao modelo e consumo. São configurações a validar; os valores usados no TCC não se tornam limites do produto.

Ao atingir limite, persistir o motivo, interromper novas respostas/tarefas automáticas e encaminhar ao técnico no ITSM com resumo sanitizado. Não zerar contadores só porque o evento foi reentregue ou o worker reiniciou. Reabertura legítima exige nova avaliação e política explícita de orçamento, sem reutilizar aprovação fora do escopo.

## Aceitação planejada

| Teste | Resultado observável esperado |
|---|---|
| Mensagem pública válida chega duas vezes | Uma decisão elegível e, quando cabível, uma resposta externa |
| Própria resposta volta por webhook/polling | Não inicia outra resposta em ciclo |
| Nota privada e mensagem de técnico | Não são divulgadas como resposta pública; tomada humana suspende execução conflitante |
| Autor divergente ou conteúdo malicioso | Não produz privilégio nem ferramenta indevida |
| Mensagem altera alvo durante aprovação | Plano anterior não é executado; nova avaliação fica rastreável |
| Limite de interações seguido de reinício | Encaminhamento continua vigente; contadores não desaparecem |
| API falha após gerar resposta | Publicação é reconciliada sem gerar resposta duplicada |

Ver [LAB016](../infraestrutura/cenarios.md#lab016), [contrato dos adaptadores](../arquitetura/adaptadores-itsm.md) e [execução controlada](../arquitetura/execucao-controlada.md). Todos os testes estão planejados, sem evidências de execução nesta entrega.
