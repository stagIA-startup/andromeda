# MVP proposto

O MVP deve provar uma coisa: **um chamado aberto na ferramenta de help desk vira uma ação correta e autorizada no Active Directory, e o resultado volta ao mesmo chamado.**

Recorte candidato para validação pela equipe. **Não aprovado nem implementado.** As metas numéricas desta página são propostas.

## Fluxo demonstrado

```mermaid
flowchart TD
    A[Chamado ou e-mail na ferramenta de help desk] --> B[Conector lê e normaliza]
    B --> C[IA escolhe a operação e preenche os parâmetros]
    C --> D[Validador e política conferem]
    D -->|Exige aprovação| E[Administrador decide no painel]
    D -->|Permitida| F[Executor age no AD]
    E -->|Aprovada e revalidada| F
    E -->|Rejeitada| H[Resultado publicado na ferramenta de help desk]
    D -->|Inválida ou proibida| H
    F --> G[Consulta independente confirma]
    G --> H
```

A IA não executa comandos livres. Ela escolhe uma operação do [catálogo](../seguranca/catalogo-operacoes.md) e preenche os parâmetros; quem autoriza e executa são componentes fora do modelo. Se nenhuma operação servir, o chamado vai para um técnico.

## O que entra

| Bloco | Entrega | Requisitos |
|---|---|---|
| Integração com a ferramenta de help desk | Receber, normalizar, deduplicar, responder e transferir ao técnico | RF001–RF008, RF010–RF011, RF014–RF015 |
| Identidades | Criar e consultar usuário em OU de laboratório | RF016–RF017, RF025, RF028 |
| Agentes | Interpretar, selecionar agente, validar, executar e verificar | RF051–RF053, RF056–RF063, RF066–RF067 |
| Painel | Acompanhar chamados e etapas, aprovar, rejeitar e consultar auditoria | RF069, RF071, RF073–RF076, RF084 |
| Segurança e auditoria | Autenticação, papéis, aprovação vinculada à operação, registros e avisos | RF091, RF093–RF098, RF100, RF102–RF105, RF112–RF113 |

A ingestão começa por consulta periódica, com retomada após falha. O webhook é validado depois, se a versão escolhida da ferramenta de help desk oferecer. Dois adaptadores simulados verificam que os agentes não dependem do fornecedor, sem declarar suporte real a um segundo ITSM. Detalhes na [matriz](../requisitos/matriz-rastreabilidade.md) e no [roteiro de e-mail e ferramenta de help desk](../infraestrutura/email-testes.md).

!!! note "Preparar agora para várias empresas"
    O MVP atende uma única organização de teste. Mesmo assim, execuções, filas, políticas e auditoria devem nascer com o identificador da organização. Incluir esse campo depois, com dados reais, custa mais e aumenta o risco de vazamento entre clientes.

O MVP também testa a base da [proteção dos dados](modelo-negocio.md#protecao-dos-dados): conteúdo criptografado no banco, texto do chamado apagado após a conclusão e nomes trocados por códigos antes de chegar ao modelo. O histórico que só a empresa consegue abrir fica para a etapa 7 do roadmap.

## O que fica fora

- GPO, alterações de rede, correlação avançada e cooperação entre agentes.
- Cobrança, planos e uso comercial por várias empresas.
- Recebimento direto de e-mail pela plataforma.
- ITSM próprio: abertura, histórico oficial, SLA e notificações continuam no sistema da empresa, conforme a [ADR-001](../arquitetura/decisoes/001-integracao-itsm.md).

Diagnóstico de rede somente de leitura e monitoramento são candidatos ao incremento seguinte. Zammad, Jira Service Management, ServiceNow e outros sistemas são expansões propostas, sem conectores implementados.

## Onde roda

| Ambiente | Local | Observação |
|---|---|---|
| Laboratório (AD, cliente Windows, ferramenta de help desk, Zabbix) | Computador da equipe, em rede isolada | Não vai para a VPS |
| Plataforma durante o MVP | Junto do laboratório | Dados sintéticos |
| Plataforma após o MVP | VPS | Ver [etapa 6 do roadmap](../desenvolvimento/roadmap.md) |
| Modelo de IA | API externa, proposta | A VPS escolhida não tem GPU. Ver [modelo de negócio](modelo-negocio.md#onde-a-ia-roda) |

## Como saber se funcionou

Usar um conjunto de pelo menos 50 chamados sintéticos rotulados, incluindo pedidos ambíguos e maliciosos.

| Critério | Meta proposta | Roteiro |
|---|---|---|
| Operação e parâmetros corretos | 90% ou mais dos pedidos claros | LAB001, LAB008 |
| Pedido ambíguo vai para esclarecimento ou técnico | 100% | LAB008 |
| Ação sem autorização válida | Nenhuma | LAB003, LAB014 |
| Texto malicioso aciona ferramenta proibida | Nenhuma vez | LAB013 |
| Conta duplicada após repetição ou falha | Nenhuma | LAB001, LAB012, LAB015 |
| Outro chamado avança enquanto um espera aprovação | Demonstrado | LAB003 |
| Resultado publicado no chamado certo, sem repetir a ação nem sobrescrever mudança humana | Demonstrado | LAB004, LAB012 |
| Conteúdo de chamado ou senha legível no banco, nos logs ou no backup | Nenhum | LAB010, ampliado com inspeção do banco e do backup |
| Nome ou login real enviado ao modelo | Nenhum no conjunto de teste | A criar |
| Custo de IA por chamado | Medido e registrado | Todos |

Os roteiros estão em [cenários de teste](../infraestrutura/cenarios.md). O MVP só é declarado concluído após a revisão pela [Definition of Done](../desenvolvimento/definition-of-done.md).

## Decisões que faltam

1. Aprovar este recorte e as metas.
2. Escolher o modelo de IA e quais dados podem ser enviados a ele.
3. Definir quem aprova cada operação e por quanto tempo a aprovação vale.
