# Monitoramento

[← Todos os módulos](../funcionais.md) · [Matriz de rastreabilidade](../matriz-rastreabilidade.md)

Requisitos propostos para implementação própria da startup. Em RF045, abrir chamado significa solicitar criação no ITSM externo pelo conector autorizado ou pela integração de monitoramento configurada, mantendo ali o registro oficial. Não há abertura de atendimento em cadastro próprio da plataforma. Prioridades são sugestões; evidências descritas são esperadas, não testes executados.

| Requisito | Prioridade sugerida | Estado |
|---|---|---|
| [RF041 — Monitorar disponibilidade dos equipamentos](#rf041) | Should | Proposto |
| [RF042 — Monitorar CPU, memória, tráfego e utilização de recursos](#rf042) | Should | Proposto |
| [RF043 — Identificar anomalias na infraestrutura](#rf043) | Could | Proposto |
| [RF044 — Gerar alertas de falhas](#rf044) | Should | Proposto |
| [RF045 — Criar chamados automaticamente a partir de eventos](#rf045) | Should | Proposto |
| [RF046 — Exibir indicadores de disponibilidade e desempenho](#rf046) | Should | Proposto |
| [RF047 — Consultar histórico de incidentes](#rf047) | Should | Proposto |
| [RF048 — Correlacionar eventos relacionados](#rf048) | Could | Proposto |
| [RF049 — Configurar limites e regras de alertas](#rf049) | Should | Proposto |
| [RF050 — Encaminhar incidentes para agentes responsáveis](#rf050) | Should | Proposto |


## RF041 — Monitorar disponibilidade dos equipamentos {#rf041}

- **Descrição:** Monitorar disponibilidade dos equipamentos no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Uma indisponibilidade simulada altera a observação de disponibilidade e mantém horário da coleta.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “monitorar disponibilidade dos equipamentos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF042 — Monitorar CPU, memória, tráfego e utilização de recursos {#rf042}

- **Descrição:** Monitorar CPU, memória, tráfego e utilização de recursos no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** As métricas coletadas exibem valor, unidade, origem e horário; amostra ausente é identificada como lacuna.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “monitorar cpu, memória, tráfego e utilização de recursos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF043 — Identificar anomalias na infraestrutura {#rf043}

- **Descrição:** Identificar anomalias na infraestrutura no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Anomalia injetada no conjunto de teste produz sinalização com regra ou modelo identificado, sem afirmar causa confirmada.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “identificar anomalias na infraestrutura”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF044 — Gerar alertas de falhas {#rf044}

- **Descrição:** Gerar alertas de falhas no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Falha simulada acima do limite gera alerta; recuperação muda o estado do mesmo incidente conforme regra.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “gerar alertas de falhas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF045 — Criar chamados automaticamente a partir de eventos {#rf045}

- **Descrição:** Criar chamados automaticamente a partir de eventos no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Evento elegível cria chamado vinculado ao alerta; reentrega não cria chamados repetidos.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “criar chamados automaticamente a partir de eventos”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF046 — Exibir indicadores de disponibilidade e desempenho {#rf046}

- **Descrição:** Exibir indicadores de disponibilidade e desempenho no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Indicadores do painel reproduzem o cálculo sobre amostras conhecidas e identificam o período e lacunas.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “exibir indicadores de disponibilidade e desempenho”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF047 — Consultar histórico de incidentes {#rf047}

- **Descrição:** Consultar histórico de incidentes no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** A consulta por período recupera incidentes conhecidos com vínculo aos chamados correspondentes.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “consultar histórico de incidentes”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF048 — Correlacionar eventos relacionados {#rf048}

- **Descrição:** Correlacionar eventos relacionados no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Could.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Eventos correlacionados no teste aparecem vinculados com justificativa; eventos independentes permanecem separados.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “correlacionar eventos relacionados”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF049 — Configurar limites e regras de alertas {#rf049}

- **Descrição:** Configurar limites e regras de alertas no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Alteração autorizada de limite passa a valer na coleta seguinte e fica versionada; limite inválido é rejeitado.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “configurar limites e regras de alertas”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)

## RF050 — Encaminhar incidentes para agentes responsáveis {#rf050}

- **Descrição:** Encaminhar incidentes para agentes responsáveis no contexto de monitoramento, respeitando o escopo do operador e as políticas vigentes. O resultado deve ser rastreável ao chamado ou à solicitação administrativa.
- **Prioridade sugerida:** Should.
- **Status:** Proposto.
- **Pré-condições:** Coletor integrado no laboratório; equipamento e eventos sintéticos conhecidos; relógios sincronizados.
- **Critérios de aceitação:** Um incidente elegível registra agente responsável; indisponibilidade do agente encaminha para atendimento humano.
- **Cenário principal:** **Dado** o ambiente descrito e uma solicitação válida, **quando** o ator autorizado solicita a capacidade “encaminhar incidentes para agentes responsáveis”, **então** o resultado observável deve atender aos critérios acima e ficar associado ao identificador da solicitação.
- **Alternativas e falhas:** repetir com identidade sem permissão e com recurso inexistente ou integração indisponível quando aplicável; negar acesso indevido e distinguir ausência de dados de erro, sem registrar sucesso nem executar alteração não autorizada. Os desvios específicos constam nos critérios acima.
- **Método de verificação:** teste de integração em laboratório com cenário positivo e negativo; comparar resposta, estado persistido e consulta independente quando houver sistema externo.
- **Evidências esperadas:** Entrada de teste, resposta observada e registros persistidos correlacionados, com dados sanitizados.
- **Dependências propostas:** [RF091](seguranca.md#rf091)
