# Painel administrativo

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. O painel supervisiona a automação; não é o portal de atendimento do funcionário. RF071–RF073 definem a visualização, no frontend administrativo próprio, dos chamados recebidos do ITSM, sua classificação, agentes e etapas da automação. O administrador decide as operações restritas nesse painel, conforme RF074–RF076. O registro oficial do atendimento e o cálculo de SLA permanecem no ITSM. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF069 — Disponibilizar painel administrativo autenticado](#rf069) | Must | Proposto |
| [RF070 — Exibir indicadores gerais da operação](#rf070) | Should | Proposto |
| [RF071 — Listar chamados e seus status](#rf071) | Must | Proposto |
| [RF072 — Exibir agente responsável por cada chamado](#rf072) | Should | Proposto |
| [RF073 — Acompanhar etapas de execução](#rf073) | Must | Proposto |
| [RF074 — Exibir solicitações pendentes de aprovação](#rf074) | Must | Proposto |
| [RF075 — Aprovar ou rejeitar operações solicitadas pela IA](#rf075) | Must | Proposto |
| [RF076 — Registrar justificativas para rejeições e aprovações excepcionais](#rf076) | Must | Proposto |
| [RF077 — Suspender ou interromper tarefas](#rf077) | Should | Proposto |
| [RF078 — Habilitar ou desabilitar funcionalidades](#rf078) | Should | Proposto |
| [RF079 — Gerenciar administradores e técnicos](#rf079) | Should | Proposto |
| [RF080 — Definir papéis e permissões](#rf080) | Should | Proposto |
| [RF081 — Configurar políticas de autorização](#rf081) | Should | Proposto |
| [RF082 — Cadastrar integrações externas](#rf082) | Should | Proposto |
| [RF083 — Gerenciar referências a credenciais e segredos](#rf083) | Should | Proposto |
| [RF084 — Consultar registros de auditoria](#rf084) | Must | Proposto |
| [RF085 — Consultar falhas e tentativas de execução](#rf085) | Should | Proposto |
| [RF086 — Exibir métricas dos agentes](#rf086) | Should | Proposto |
| [RF087 — Consultar consumo de tokens e custos](#rf087) | Could | Proposto |
| [RF088 — Gerar relatórios operacionais](#rf088) | Should | Proposto |
| [RF089 — Configurar notificações administrativas](#rf089) | Should | Proposto |
| [RF090 — Configurar modelos de IA por agente](#rf090) | Could | Proposto |


## RF069 — Disponibilizar painel administrativo autenticado {#rf069}

- **Descrição:** Disponibilizar painel administrativo autenticado no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Sessão válida acessa o painel; sessão ausente ou expirada recebe recusa sem expor dados administrativos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “disponibilizar painel administrativo autenticado”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF070 — Exibir indicadores gerais da operação {#rf070}

- **Descrição:** Exibir indicadores gerais da operação no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Totais do painel coincidem com chamados e execuções de um conjunto conhecido no período selecionado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exibir indicadores gerais da operação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF071 — Listar chamados e seus status {#rf071}

- **Descrição:** Listar chamados e seus status no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** O frontend administrativo lista os chamados externos recebidos para automação, com ID/origem, classificação ou indicação de classificação pendente, estado local da execução e link ao ITSM. Filtros por estado retornam apenas itens compatíveis e autorizados ao operador; status oficial externo aparece separado do estado de automação.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “listar chamados e seus status”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF072 — Exibir agente responsável por cada chamado {#rf072}

- **Descrição:** Exibir agente responsável por cada chamado no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** O painel exibe o identificador do agente atribuído ou informa ausência de atribuição.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exibir agente responsável por cada chamado”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF073 — Acompanhar etapas de execução {#rf073}

- **Descrição:** Acompanhar etapas de execução no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** A linha do tempo exibe etapas persistidas e distingue execução ativa de espera por aprovação.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “acompanhar etapas de execução”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF074 — Exibir solicitações pendentes de aprovação {#rf074}

- **Descrição:** Exibir solicitações pendentes de aprovação no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** A lista apresenta apenas aprovações pendentes no escopo do administrador e não inclui pedidos já decididos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exibir solicitações pendentes de aprovação”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF075 — Aprovar ou rejeitar operações solicitadas pela IA {#rf075}

- **Descrição:** Aprovar ou rejeitar operações solicitadas pela IA no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Decisão de aprovador autorizado muda o pedido uma única vez; rejeição impede a execução.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “aprovar ou rejeitar operações solicitadas pela ia”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF074](#rf074), [RF097](seguranca.md#rf097)

## RF076 — Registrar justificativas para rejeições e aprovações excepcionais {#rf076}

- **Descrição:** Registrar justificativas para rejeições e aprovações excepcionais no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Rejeição ou aprovação excepcional sem justificativa é recusada; texto válido fica ligado à decisão.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “registrar justificativas para rejeições e aprovações excepcionais”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF077 — Suspender ou interromper tarefas {#rf077}

- **Descrição:** Suspender ou interromper tarefas no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Uma tarefa suspensa não inicia novas etapas até retomada válida; interrupção registra estado final aplicável.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “suspender ou interromper tarefas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF078 — Habilitar ou desabilitar funcionalidades {#rf078}

- **Descrição:** Habilitar ou desabilitar funcionalidades no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Funcionalidade desabilitada deixa de aceitar novas operações e registra responsável pela mudança.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “habilitar ou desabilitar funcionalidades”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF079 — Gerenciar administradores e técnicos {#rf079}

- **Descrição:** Gerenciar administradores e técnicos no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Operador autorizado cria e remove vínculos administrativos sem elevar seu próprio privilégio indevidamente.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerenciar administradores e técnicos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF080 — Definir papéis e permissões {#rf080}

- **Descrição:** Definir papéis e permissões no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Uma mudança de papel altera permissões efetivas no próximo acesso verificado e é auditada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “definir papéis e permissões”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF081 — Configurar políticas de autorização {#rf081}

- **Descrição:** Configurar políticas de autorização no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Uma política válida fica versionada e passa a orientar a execução; política inválida não substitui a vigente.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar políticas de autorização”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF082 — Cadastrar integrações externas {#rf082}

- **Descrição:** Cadastrar integrações externas no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Cadastro de integração armazena endpoint e referência de segredo; teste sem conectividade registra falha explícita.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “cadastrar integrações externas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF083 — Gerenciar referências a credenciais e segredos {#rf083}

- **Descrição:** Gerenciar referências a credenciais e segredos no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** O painel persiste apenas referência ao segredo e nunca devolve seu valor em resposta ou log.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerenciar referências a credenciais e segredos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF084 — Consultar registros de auditoria {#rf084}

- **Descrição:** Consultar registros de auditoria no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Must.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Busca autorizada retorna eventos com correlação; operador sem permissão não obtém os registros.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar registros de auditoria”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF085 — Consultar falhas e tentativas de execução {#rf085}

- **Descrição:** Consultar falhas e tentativas de execução no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Uma execução com falha mostra tentativas, erros sanitizados e estado final compatível com o histórico.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar falhas e tentativas de execução”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF086 — Exibir métricas dos agentes {#rf086}

- **Descrição:** Exibir métricas dos agentes no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Métricas por agente correspondem às execuções de teste e indicam janela de apuração.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exibir métricas dos agentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF087 — Consultar consumo de tokens e custos {#rf087}

- **Descrição:** Consultar consumo de tokens e custos no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Consumo conhecido gera total de tokens e estimativa de custo com modelo e tabela de preço identificados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar consumo de tokens e custos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF088 — Gerar relatórios operacionais {#rf088}

- **Descrição:** Gerar relatórios operacionais no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Relatório do período reproduz totais do conjunto de teste e respeita o escopo do operador.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerar relatórios operacionais”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF089 — Configurar notificações administrativas {#rf089}

- **Descrição:** Configurar notificações administrativas no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Uma regra de notificação salva é aplicada ao próximo evento correspondente e registra entrega ou erro.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar notificações administrativas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF090 — Configurar modelos de IA por agente {#rf090}

- **Descrição:** Configurar modelos de IA por agente no contexto de painel administrativo, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Administrador autenticado com papel de teste; dados conhecidos de chamados, agentes e execuções.
- **Critérios de aceitação:** Modelo configurado fica ligado à versão do agente; identificador indisponível impede ativação da configuração.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar modelos de ia por agente”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)
