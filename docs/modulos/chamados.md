# Integração e automação de chamados ITSM

**Decisão de produto:** automatizar atendimento sem substituir o ITSM da empresa. **Estado de implementação:** proposto. Cobertura: [RF001–RF015](../requisitos/funcionais/chamados.md#rf001).

## Divisão de responsabilidades

| ITSM existente | Plataforma de automação |
|---|---|
| Abertura e cadastro oficial dos chamados | Recebimento de eventos e referência ao chamado externo |
| Coleta do e-mail corporativo, quando configurada | Webhook autenticado ou consulta periódica à API |
| Descrição, solicitantes, anexos, prioridade, SLA e histórico oficial | Contexto mínimo normalizado e rastreabilidade da execução |
| Status de atendimento e notificações ao funcionário | Estado de execução, políticas, aprovação, tentativas e auditoria |
| Interface do funcionário e atendimento humano | Painel administrativo para supervisionar a IA |

## Atendimento esperado

O funcionário usa o portal do ITSM ou seu canal de e-mail. O conector consulta o chamado e o solicitante, normaliza dados e alimenta o backend. O orquestrador seleciona agente; políticas independentes da IA autorizam ferramentas e exigem aprovação quando necessário. Resultado verificado, resposta e transição autorizada voltam ao mesmo ITSM.

GLPI, Zammad, Jira Service Management, ServiceNow e outros fornecedores com interfaces adequadas são candidatos de integração, não capacidades implementadas. O GLPI representa o ITSM externo no laboratório.

## Estado e sincronização

Estados locais candidatos incluem recebido, em análise, aguardando validação de identidade, aguardando aprovação, em execução, resultado incerto, encaminhado ao humano, concluído, cancelado e publicação pendente. O estado da execução e o estado de sincronização podem coexistir: execução concluída com publicação pendente é possível.

Esses estados não são uma nova máquina de atendimento do funcionário. Status, resolução, reabertura, prioridade e SLA oficiais vêm do ITSM e são mapeados explicitamente. Mudança humana concorrente e eventos fora de ordem exigem reconciliação, sem sobrescrita automática.

## Conector e validação

O [contrato comum](../arquitetura/adaptadores-itsm.md) separa agentes de APIs proprietárias e padroniza capacidades, autenticação, dados, respostas e falhas. A chave do chamado inclui organização, integração e ID externo. Eventos repetidos não geram novo efeito e falhas de API preservam publicações pendentes.

Validar webhook, polling paginado, resposta pública/nota privada, status, tomada humana, reabertura e recuperação em laboratório. Identidade do solicitante exige vínculo verificado; e-mail e texto não autorizam operações. Anexos exigem limites e tratamento de instruções maliciosas.

## Limites

O frontend administrativo próprio mostra os chamados em automação, sua classificação, etapas e pedidos de autorização. A interface de abertura e acompanhamento do funcionário, o SLA oficial e suas notificações continuam no ITSM externo. Integração direta com e-mail pode ser estudada futuramente; não integra o fluxo principal. Veja a [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md) e o [histórico dos requisitos](../requisitos/historico-chamados.md).

## Acompanhamento da conversa

A [continuidade da conversa no ITSM](conversas-itsm.md) detalha mensagens públicas de solicitantes validados, notas privadas, tomada humana, eco da integração e limites de interações. A própria resposta da IA não dispara nova interação, e uma mensagem durante aprovação não concede autorização para o plano antigo.
