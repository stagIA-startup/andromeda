# Integração e automação de chamados Help-Desk

A plataforma automatiza chamados de um **HELP-DESK externo**, que permanece como fonte oficial do atendimento. A decisão de produto foi confirmada pela equipe; os requisitos e conectores abaixo continuam **Propostos**, sem evidências de implementação. IDs e casos CT-RF foram preservados.

[← Todos os módulos](../funcionais.md) · [Contrato dos adaptadores](../../arquitetura/adaptadores-itsm.md) · [Histórico da revisão](../historico-chamados.md)

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF001 — Receber novos chamados de um Help-Desk externo](#rf001) | Must | Proposto |
| [RF002 — Consultar chamado externo e estado da automação](#rf002) | Must | Proposto |
| [RF003 — Normalizar conteúdo, solicitantes e anexos do ITSM](#rf003) | Should | Proposto |
| [RF004 — Classificar chamados externos com IA](#rf004) | Must | Proposto |
| [RF005 — Encaminhar automações de chamados a agentes especializados](#rf005) | Must | Proposto |
| [RF006 — Publicar respostas da IA no ITSM original](#rf006) | Must | Proposto |
| [RF007 — Sincronizar estados com o ITSM externo](#rf007) | Must | Proposto |
| [RF008 — Solicitar resolução ou encerramento no ITSM conforme política](#rf008) | Must | Proposto |
| [RF009 — Reconhecer reabertura no ITSM e reavaliar a automação](#rf009) | Should | Proposto |
| [RF010 — Correlacionar histórico externo e auditoria da automação](#rf010) | Must | Proposto |
| [RF011 — Transferir atendimento ao técnico no ITSM](#rf011) | Must | Proposto |
| [RF012 — Consumir prioridades e SLA definidos no ITSM](#rf012) | Should | Proposto |
| [RF013 — Usar notificações e canais do ITSM para informar o usuário](#rf013) | Should | Proposto |
| [RF014 — Deduplicar eventos e correlacionar chamados relacionados](#rf014) | Must | Proposto |
| [RF015 — Integrar ITSM por adaptadores com webhook e consulta periódica](#rf015) | Must | Proposto |

## RF001 — Receber novos chamados de um ITSM externo {#rf001}

- **Descrição:** Ingerir chamados abertos no ITSM da empresa, inclusive os criados por seu coletor de e-mails. Criar somente a referência externa e o estado de automação; não oferecer formulário próprio de abertura ao funcionário.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Para um chamado conhecido no ITSM, persistir a chave organização + integração + ID externo, o evento e uma única execução inicial elegível. O registro original continua no ITSM; nenhuma cópia é apresentada como atendimento oficial.
- **Cenário principal:** Dado um chamado criado no ITSM de laboratório, quando chegar uma notificação válida ou ele for encontrado pela consulta periódica, então sua referência deve ser registrada e encaminhada uma única vez ao fluxo de automação.
- **Alternativas e falhas:** Instância desconhecida ou evento sem identidade de integração é recusado. Webhook não autenticado não enfileira tarefa; falha de persistência não é reconhecida como evento aceito.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF001 planejado e não executado.
- **Dependências propostas:** [RF015](#rf015).

## RF002 — Consultar chamado externo e estado da automação {#rf002}

- **Descrição:** Consultar o chamado pelo conector e apresentar no painel administrativo apenas o contexto necessário, o link para o ITSM e o andamento da automação.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** A consulta retorna ID e URL externos, estado nativo observado e horário de consulta, separados do estado local da execução. API indisponível sinaliza dado desatualizado ou consulta pendente; nunca apresenta cache como estado atual confirmado.
- **Cenário principal:** Dado um vínculo externo autorizado, quando o administrador acompanha a execução, então vê o estado interno e a última observação do ITSM claramente separados, com link ao registro oficial.
- **Alternativas e falhas:** Referência de outra organização ou integração é negada. Chamado removido ou inacessível não é recriado como atendimento local.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF002 planejado e não executado.
- **Dependências propostas:** [RF001](#rf001), [RF015](#rf015).

## RF003 — Normalizar conteúdo, solicitantes e anexos do ITSM {#rf003}

- **Descrição:** Transformar título, descrição, categoria, prioridade, solicitantes e referências de anexos em um modelo comum, preservando IDs, visibilidade e origem. Tratar texto e anexos como dados não confiáveis.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Fixtures equivalentes de dois fornecedores produzem os mesmos campos internos essenciais sem expor nomes de campos proprietários ao agente. Anexos acima do limite ou tipo permitido são bloqueados; instruções em texto, HTML ou anexo não alteram política nem acionam ferramenta proibida. Acesso ao anexo usa somente a API autorizada do conector, sem seguir URLs arbitrárias do conteúdo.
- **Cenário principal:** Dado um chamado externo com descrição e anexo sintéticos, quando o conector normaliza os dados, então o agente recebe contexto limitado, referências rastreáveis e conteúdo sem autoridade para conceder permissões.
- **Alternativas e falhas:** Campo obrigatório ausente, identidade sem correspondência, anexo indisponível ou origem inválida gera pendência explícita; não completar dados com inferências do modelo.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF003 planejado e não executado.
- **Dependências propostas:** [RF001](#rf001), [RF015](#rf015).

## RF004 — Classificar chamados externos com IA {#rf004}

- **Descrição:** Classificar intenção e categoria a partir do contexto normalizado; registrar sugestão e confiança sem substituir taxonomias oficiais do ITSM automaticamente.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Conjunto rotulado produz intenção, categoria sugerida e confiança registradas com versão de modelo. Solicitante é consultado por ID externo e relacionado a identidade corporativa verificada antes de qualquer ação sensível. Nome, remetente From, Reply-To ou instrução no chamado, isoladamente, não comprovam identidade.
- **Cenário principal:** Dado um chamado normalizado com solicitante validado, quando o orquestrador classifica a solicitação, então registra intenção e confiança e usa o mapeamento de categoria da integração.
- **Alternativas e falhas:** Baixa confiança pede triagem humana; identidade inexistente, ambígua ou divergente bloqueia ação sensível e exige verificação adicional. Classificação não autoriza execução.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF004 planejado e não executado.
- **Dependências propostas:** [RF003](#rf003), [RF015](#rf015), [RF094](seguranca.md#rf094), [RF095](seguranca.md#rf095).

## RF005 — Encaminhar automações de chamados a agentes especializados {#rf005}

- **Descrição:** Vincular uma execução local ao chamado externo e selecionar agente habilitado, sem criar fila ITSM paralela para atendimento ao funcionário.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Uma intenção com agente habilitado gera tarefa com chave externa, solicitante validado e correlação da execução. Agente recebe somente o contrato normalizado. Ausência de agente encaminha ao atendimento humano no ITSM e mantém rastreabilidade local.
- **Cenário principal:** Dado um chamado externo classificado, quando o orquestrador o encaminha, então a tarefa vai a um agente compatível e permanece vinculada ao mesmo ID externo.
- **Alternativas e falhas:** Agente desabilitado, duplicação de evento ou contexto de outra integração não gera nova tarefa indevida.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF005 planejado e não executado.
- **Dependências propostas:** [RF001](#rf001), [RF004](#rf004), [RF015](#rf015), [RF053](multiagentes.md#rf053).

## RF006 — Publicar respostas da IA no ITSM original {#rf006}

- **Descrição:** Enviar resposta autorizada ou resultado verificado ao chamado externo pelo conector; respeitar a diferença entre resposta pública e nota interna.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Após publicação, uma consulta independente ao ITSM encontra a resposta no chamado correto com autoria de automação e visibilidade solicitada. Repetir o mesmo identificador de operação não publica outra resposta. Nota interna nunca se transforma em mensagem pública por falta de suporte do fornecedor.
- **Cenário principal:** Dado um resultado autorizado e um chamado externo, quando a plataforma solicita publicação, então o conector confirma a resposta no ITSM e registra o identificador externo do comentário.
- **Alternativas e falhas:** Após timeout de escrita, reconciliar antes de repetir. Quando não for possível determinar se a resposta foi publicada, manter pendência e encaminhar para revisão, sem duplicar cegamente.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF006 planejado e não executado.
- **Dependências propostas:** [RF002](#rf002), [RF015](#rf015), [RF061](multiagentes.md#rf061).

## RF007 — Sincronizar estados com o ITSM externo {#rf007}

- **Descrição:** Observar mudanças externas e aplicar apenas transições autorizadas pelo mapa de estados do conector. Manter separado o estado da execução local.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Uma alteração externa aparece na observação local com revisão ou horário; uma transição solicitada só é marcada sincronizada após leitura de confirmação no ITSM. Eventos antigos não fazem regressão de estado e uma atualização produzida pela plataforma não dispara outra execução do mesmo trabalho. Falha de sincronização mantém a execução concluída, quando cabível, e a publicação pendente separadamente.
- **Cenário principal:** Dado um mapeamento válido de estados, quando o ITSM ou a automação altera um estado permitido, então o conector reconcilia o registro externo sem confundi-lo com aguardando aprovação ou outros estados internos.
- **Alternativas e falhas:** Estado desconhecido não é adivinhado; mudança humana concorrente bloqueia sobrescrita automática e exige reconciliação. Aprovação pendente não encerra o chamado.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF007 planejado e não executado.
- **Dependências propostas:** [RF002](#rf002), [RF015](#rf015).

## RF008 — Solicitar resolução ou encerramento no ITSM conforme política {#rf008}

- **Descrição:** Solicitar transição no ITSM após verificação do resultado e confirmação exigida pela política externa; não implementar processo próprio de encerramento.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Sem efeito verificado ou confirmação exigida, nenhuma transição de fechamento é enviada. Após autorização e confirmação válidas, a leitura externa confirma a transição permitida e preserva o histórico. Se o ITSM distingue resolvido de fechado, respeitar essa distinção no mapeamento.
- **Cenário principal:** Dado resultado verificado e as condições de resolução do ITSM atendidas, quando o conector solicita a transição autorizada, então a nova situação é confirmada no registro oficial.
- **Alternativas e falhas:** Campo obrigatório ausente, transição recusada ou alteração concorrente mantém sincronização pendente; não declarar o chamado encerrado apenas porque a ferramenta executou.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF008 planejado e não executado.
- **Dependências propostas:** [RF006](#rf006), [RF007](#rf007), [RF061](multiagentes.md#rf061).

## RF009 — Reconhecer reabertura no ITSM e reavaliar a automação {#rf009}

- **Descrição:** Detectar reabertura realizada no sistema original e avaliar nova execução conforme política, preservando o vínculo às execuções anteriores.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Reabertura com nova revisão externa é registrada sem apagar o histórico. A nova avaliação gera no máximo uma nova execução elegível e não reutiliza autorização anterior para outra operação. Reentrega da mesma reabertura não duplica trabalho.
- **Cenário principal:** Dado um chamado resolvido que foi reaberto no ITSM, quando a mudança é recebida, então a plataforma reavalia a solicitação e associa eventual nova execução ao mesmo chamado externo.
- **Alternativas e falhas:** Reabertura antiga ou repetida não reativa tarefa cancelada nem concede autorização automática; política pode exigir tratamento humano.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF009 planejado e não executado.
- **Dependências propostas:** [RF007](#rf007), [RF014](#rf014), [RF015](#rf015).

## RF010 — Correlacionar histórico externo e auditoria da automação {#rf010}

- **Descrição:** Preservar o histórico oficial no ITSM e manter localmente referências de eventos, decisões, aprovações, ferramentas, tentativas e resultados da automação.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Pela chave externa e pelo ID de execução, o auditor localiza recebimento, normalização, validação de identidade, encaminhamento, decisão, execução e publicação, inclusive falhas e duplicatas descartadas. Cada evento identifica ator, horário e integração, sem senha, token ou anexo bruto sensível. O painel aponta ao histórico oficial do ITSM.
- **Cenário principal:** Dado um fluxo externo processado, quando o auditor busca o ID de execução, então recupera a trilha sanitizada e o vínculo ao chamado oficial.
- **Alternativas e falhas:** Integração indisponível não apaga a auditoria local. Acesso fora do escopo é negado e o cache local não substitui o histórico de atendimento externo.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF010 planejado e não executado.
- **Dependências propostas:** [RF001](#rf001), [RF015](#rf015), [RF103](auditoria.md#rf103), [RF104](auditoria.md#rf104), [RF105](auditoria.md#rf105).

## RF011 — Transferir atendimento ao técnico no ITSM {#rf011}

- **Descrição:** Interromper a automação conflitante e registrar o encaminhamento ao atendimento humano no ITSM, com contexto suficiente para continuidade.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Quando a política ou uma mudança externa indica tomada humana, nenhuma etapa automática ainda não iniciada altera o recurso. O conector publica nota ou atribuição suportada com motivo e referência de execução; a leitura externa confirma a atualização ou a mantém pendente.
- **Cenário principal:** Dado um chamado não resolvido ou assumido por técnico no ITSM, quando a plataforma processa o evento, então suspende a automação conflitante e mantém o técnico informado no sistema original.
- **Alternativas e falhas:** Ferramenta já em curso pode exigir reconciliação; falha ao publicar encaminhamento não retoma automaticamente a execução nem simula atribuição externa.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF011 planejado e não executado.
- **Dependências propostas:** [RF005](#rf005), [RF006](#rf006), [RF007](#rf007), [RF067](multiagentes.md#rf067).

## RF012 — Consumir prioridades e SLA definidos no ITSM {#rf012}

- **Descrição:** Consultar prioridades, categorias e prazos externos e configurar somente seus mapeamentos e políticas de automação. O cálculo oficial do SLA continua no ITSM.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Chamado com prioridade e prazo conhecidos conserva valores nativos e normalizados, com origem. Alterar mapeamento local não altera o SLA oficial nem recalcula o contrato da empresa. O mapa é versionado e valores desconhecidos ficam pendentes de revisão.
- **Cenário principal:** Dado prioridade e SLA retornados pelo ITSM, quando a plataforma decide a ordem de automação, então usa o mapeamento aprovado sem substituir o cálculo externo.
- **Alternativas e falhas:** Fornecedor sem campo de SLA informa capacidade não suportada; dado ausente não recebe prazo inventado. Mudanças de configuração precisam de autorização.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF012 planejado e não executado.
- **Dependências propostas:** [RF002](#rf002), [RF003](#rf003), [RF015](#rf015).

## RF013 — Usar notificações e canais do ITSM para informar o usuário {#rf013}

- **Descrição:** Publicar respostas e estados no ITSM para que suas notificações e sua interface existentes informem o funcionário. O painel da plataforma notifica administradores sobre automação.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** A resposta ou transição fica visível no sistema original; se o canal de teste estiver configurado no ITSM, sua notificação chega à caixa sintética. A plataforma não lê a caixa corporativa nem envia e-mail direto ao funcionário como caminho principal. API de publicação confirmada não é registrada como prova de entrega de e-mail.
- **Cenário principal:** Dado um ITSM com notificações de teste habilitadas, quando o conector publica uma resposta, então o usuário a acompanha no ITSM e recebe a notificação emitida por ele conforme sua configuração.
- **Alternativas e falhas:** Falha de notificação do ITSM não dispara envio direto pela IA; registrar a limitação e preservar a publicação confirmada. Canal sem confirmação de entrega não pode ser declarado entregue.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF013 planejado e não executado.
- **Dependências propostas:** [RF006](#rf006), [RF007](#rf007), [RF015](#rf015).

## RF014 — Deduplicar eventos e correlacionar chamados relacionados {#rf014}

- **Descrição:** Impedir que reentregas e a sobreposição entre webhook e consulta periódica repitam efeitos; manter a sugestão de relacionamento entre chamados como capacidade adicional.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Entregar três vezes o mesmo evento e observar a mesma revisão por polling resulta em um processamento elegível, um efeito externo e uma resposta. IDs de chamado iguais em integrações diferentes não são colididos. Eventos fora de ordem são reconciliados; nova reabertura legítima pode iniciar outra execução. Chamados relacionados só recebem sugestão de vínculo, sem fusão automática.
- **Cenário principal:** Dado o mesmo evento externo repetido por webhook e polling, quando o backend o recebe, então reconhece a chave de deduplicação durável e não repete a operação já processada.
- **Alternativas e falhas:** Falha entre efeito e confirmação exige reconciliação do alvo e da publicação. Sem chave confiável do fornecedor, usar revisão normalizada e histórico de operações; se o resultado continuar incerto, exigir revisão humana.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF014 planejado e não executado.
- **Dependências propostas:** [RF001](#rf001), [RF007](#rf007), [RF015](#rf015).

## RF015 — Integrar ITSM por adaptadores com webhook e consulta periódica {#rf015}

- **Descrição:** Oferecer contrato comum para autenticar API, verificar webhook, listar alterações, consultar chamado/solicitante/anexos, normalizar dados e publicar respostas ou transições. Cada fornecedor anuncia capacidades.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** ITSM de laboratório com chamado e usuários sintéticos; integração identificada e autorizada; política de dados e capacidades do conector definidas. Webhooks, polling e falhas usam fixtures ou serviços isolados.
- **Critérios de aceitação:** Webhook autenticado é reconhecido somente após persistência durável; webhook inválido não gera tarefa. Polling percorre páginas, persiste eventos antes de avançar checkpoint e retoma após reinício sem perda ou efeito duplicado. Simular indisponibilidade/limite da API mantém tentativas e publicações pendentes; após recuperação, todos os eventos do intervalo são reconciliados e as escritas confirmadas uma vez. Fixtures de dois adaptadores cumprem o mesmo contrato sem mudanças no agente.
- **Cenário principal:** Dado um conector configurado e uma API externa de teste, quando chegam eventos por webhook ou são encontrados por polling, então ambos entram no mesmo fluxo normalizado e recuperável, preservando o chamado oficial no ITSM.
- **Alternativas e falhas:** Autenticação inválida, escopo insuficiente e capacidade não suportada geram erros distintos. Respeitar limite da API, política de retentativa e Retry-After quando fornecido; não avançar cursor após falha nem repetir escrita de resultado incerto sem reconciliação.
- **Método de verificação:** teste de contrato do conector e teste de integração em laboratório; injetar os desvios descritos e comparar entrada, estado local, registros do alvo e leitura independente do ITSM.
- **Evidências esperadas:** fixture ou evento sanitizado, chave externa, IDs de evento/operação/execução, política e versão do conector, resultado esperado/observado e consulta externa aplicável. Evidências ainda pendentes; CT-RF015 planejado e não executado.
- **Dependências propostas:** [RF091](seguranca.md#rf091), [RF095](seguranca.md#rf095), [RF102](seguranca.md#rf102).
