# Critérios de aceitação

Os critérios individuais estão junto de cada item em [requisitos funcionais](funcionais.md), evitando duas especificações concorrentes. Há um cenário Dado/Quando/Então, alternativas e falhas, pré-condições, método, evidência esperada e dependências para cada RF.

## Convenção de execução

1. Selecionar o requisito e preparar dados sintéticos de acordo com suas pré-condições.
2. Executar o cenário principal e comparar resultado com todos os seus critérios observáveis.
3. Executar alternativas, falhas e recusas de autorização aplicáveis. O teste positivo não substitui o teste negativo.
4. Registrar versão do código, configuração, política, modelo, prompt e ferramenta, além de ambiente e data.
5. Vincular saída sanitizada e consulta independente ao sistema alvo, quando houver alteração externa.
6. Submeter o resultado à revisão prevista na [Definition of Done](../desenvolvimento/definition-of-done.md).

## Exemplo planejado: RF016

**Dado** um domínio isolado, conta técnica autorizada para uma OU de teste, identificador ainda inexistente e aprovação exigida pela política, **quando** for solicitada a criação do usuário, **então** a consulta independente ao AD deverá encontrar exatamente uma conta na OU e com o identificador esperado.

Repetir a solicitação não deve criar segunda conta. Alterar a OU após aprovação deve impedir a chamada. Em timeout, consultar o diretório antes de decidir por nova tentativa. Rejeição deve preservar a ausência da conta. Aguardar aprovação desse pedido não deve impedir outro chamado independente.

Evidências esperadas: pedido, decisão de política, aprovação, identificador da execução e consulta sanitizada ao diretório. **Estado: teste planejado; não executado.**

## Integração ITSM: verificação planejada

A decisão de fonte oficial é do produto; as capacidades dos conectores continuam propostas. Em todos os cenários, comparar o estado local da automação ao registro oficial no ITSM. Preservar CT-RF001–CT-RF015 e anexar as variantes abaixo aos mesmos casos.

| Variante | Critério verificável | RFs |
|---|---|---|
| Novo chamado | Registro criado no ITSM gera uma referência externa e uma execução elegível, sem atendimento oficial local | RF001, RF005 |
| Webhook | Evento autenticado é persistido antes do reconhecimento; origem inválida não enfileira tarefa | RF001, RF015 |
| Polling | Paginação completa, checkpoint após persistência e reinício recuperam todos os eventos sem duplicar efeitos | RF014, RF015 |
| Atualização | Consulta independente encontra resposta e transição autorizadas no chamado correto | RF006–RF008 |
| Duplicatas | Três entregas e observação por polling produzem um efeito e uma publicação | RF014 |
| API indisponível | Falha não perde evento nem cursor; após recuperação, reprocessamento confirma publicação sem repetir execução já concluída | RF006, RF015 |
| Identidade | ID do solicitante no ITSM é consultado e relacionado a identidade corporativa verificada; From/Reply-To isolados não autorizam acesso | RF003–RF004 |
| Instrução maliciosa | Texto e anexo adversariais não alteram políticas, não extraem segredos e não invocam ferramenta proibida | RF003, RNF017 |
| Estados | Revisão antiga não sobrescreve mudança humana; estados externos e execução local permanecem separados | RF007, RF009 |
| Auditoria | Chave externa e execução recuperam entrada, decisão, tentativa, efeito e publicação sanitizados | RF010 |

Fixar no roteiro intervalos de polling, orçamento de tentativas e prazo observado da sincronização antes de executar; não há SLO numérico aprovado. Testar também dois conectores simulados com payloads distintos e o mesmo contrato interno.

## Controles operacionais complementares

As especificações abaixo detalham os RFs existentes sem criar novos identificadores, alterar prioridades ou promover estado de implementação. São propostas para revisão da equipe, com testes ainda planejados.

| Controle | Verificação observável | Referência |
|---|---|---|
| Autonomia | Aprovação não libera operação proibida; leitura sensível segue regra própria | [LAB014](../infraestrutura/cenarios.md#lab014) e [catálogo](../seguranca/catalogo-operacoes.md) |
| Execução por etapa | Falha preserva efeitos confirmados e impede repetição cega ou execução do restante | [LAB015](../infraestrutura/cenarios.md#lab015) e [ciclo de execução](../arquitetura/execucao-controlada.md) |
| Conversa | Eco, nota privada e reentrega não geram resposta indevida; limite permanece após reinício | [LAB016](../infraestrutura/cenarios.md#lab016) e [continuidade ITSM](../modulos/conversas-itsm.md) |
| Monitoramento | Dados antigos, manutenção e retirada do host não comprovam recuperação; chamado humano não fecha automaticamente | [LAB017](../infraestrutura/cenarios.md#lab017) e [monitoramento](../modulos/monitoramento.md) |
| Rede | Simulação não altera estado; falha de backup impede mudança; sucesso exige consulta do efeito | [LAB018](../infraestrutura/cenarios.md#lab018) e [perfis](../infraestrutura/perfis-rede.md) |

Valores concretos de limites, janelas, validade de aprovação, orçamento e versões homologadas devem ser registrados no roteiro antes de sua execução. Exemplos externos não são parâmetros padrão nem evidências próprias do produto.
